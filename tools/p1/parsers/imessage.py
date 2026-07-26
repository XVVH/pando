"""Parser for the macOS iMessage store (chat.db, SQLite).

Copy the database first rather than reading the live one:
    mkdir -p ~/pando-exports/imessage
    cp ~/Library/Messages/chat.db ~/pando-exports/imessage/chat.db
(Reading ~/Library/Messages requires granting the terminal Full Disk Access.)

Modern macOS often leaves message.text NULL and stores the body in the
attributedBody typedstream blob; a best-effort decoder is included. Rows whose
text cannot be recovered are counted as skipped, not silently dropped.
"""

from __future__ import annotations

import os
import re
import sqlite3

from .common import make_meta, note_ts, warn

_APPLE_EPOCH = 978307200  # 2001-01-01 in unix seconds

_QUERY = """
SELECT m.ROWID, m.date, m.is_from_me, m.text, m.attributedBody,
       c.ROWID, c.style
FROM message m
LEFT JOIN chat_message_join cmj ON cmj.message_id = m.ROWID
LEFT JOIN chat c ON c.ROWID = cmj.chat_id
"""


def _apple_ts(raw):
    if raw is None:
        return None
    try:
        v = float(raw)
    except (TypeError, ValueError):
        return None
    if v > 1e12:          # nanoseconds since 2001 (High Sierra and later)
        v /= 1e9
    return v + _APPLE_EPOCH


def _decode_attributed_body(blob) -> str | None:
    """Best-effort extraction of the NSString payload from a typedstream blob."""
    if not blob:
        return None
    data = bytes(blob)
    idx = data.find(b"NSString")
    if idx == -1:
        return None
    # Payload starts shortly after the class name; a marker byte precedes the
    # string, with 0x81 signalling a two-byte little-endian length.
    start = idx + len(b"NSString") + 5
    if start >= len(data):
        return None
    try:
        if data[start] == 0x81:
            length = int.from_bytes(data[start + 1:start + 3], "little")
            begin = start + 3
        else:
            length = data[start]
            begin = start + 1
        text = data[begin:begin + length].decode("utf-8", errors="ignore")
        return text if text.strip() else None
    except (IndexError, ValueError):
        # Fallback: longest printable run after the marker.
        runs = re.findall(rb"[\x20-\x7e\xc2-\xf4][\x20-\x7e\x80-\xbf]{3,}", data[start:])
        if runs:
            return max(runs, key=len).decode("utf-8", errors="ignore")
        return None


def parse(db_path: str):
    """Yield (records, meta) for an iMessage chat.db copy."""
    meta = make_meta("imessage")
    records = []

    path = os.path.expanduser(db_path)
    if not os.path.exists(path):
        warn(meta, f"not found: {path}")
        return records, meta

    try:
        conn = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        rows = conn.execute(_QUERY)
    except sqlite3.Error as e:
        warn(meta, f"sqlite error: {e}")
        return records, meta

    chats = set()
    try:
        for _rowid, raw_date, is_from_me, text, ablob, chat_rowid, style in rows:
            meta["total_seen"] += 1
            ts = _apple_ts(raw_date)
            note_ts(meta, ts)
            kind = "group" if style == 43 else "dm"
            channel_key = f"imessage:{chat_rowid if chat_rowid is not None else 'orphan'}"
            chats.add(channel_key)

            if not is_from_me:
                meta["other_side_seen"] += 1
                continue

            body = (text or "").strip() or _decode_attributed_body(ablob)
            if not body or not body.strip():
                meta["skipped"] += 1
                continue
            # U+FFFC marks attachment-only messages.
            body = body.replace("￼", "").strip()
            if not body:
                meta["excluded"] += 1
                continue

            meta["owner_kept"] += 1
            records.append({
                "source": "imessage", "kind": kind, "channel_key": channel_key,
                "guild_id": None, "is_owner": True, "ts": ts, "text": body,
            })
    except sqlite3.Error as e:
        warn(meta, f"sqlite error mid-read: {e}")
    finally:
        conn.close()

    meta["channels"] = len(chats)
    return records, meta
