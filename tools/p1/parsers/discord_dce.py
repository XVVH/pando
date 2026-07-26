"""Parser for DiscordChatExporter JSON exports.

DCE (https://github.com/Tyrrrz/DiscordChatExporter) exports one JSON file per
channel and works with either a bot token (ToS-clean; add the bot to servers
you or a friend admin) or a user token (self-botting; a dated owner decision
per the P1 protocol). This parser is capture-method-agnostic: it reads files
you already have.

Unlike the official data package, DCE exports contain BOTH sides of the
conversation. Third-party text is dropped here at parse time (counts only),
same as every other parser. Keep the export files under an ignored data root;
they contain other people's messages.

Point the config at a directory; every *.json file under it is attempted.
"""

from __future__ import annotations

import json
import os
from datetime import datetime, timezone

from .common import make_meta, note_ts, warn

_KEEP_TYPES = {"Default", "Reply", None}


def _parse_ts(raw):
    if not raw:
        return None
    try:
        dt = datetime.fromisoformat(str(raw).replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.timestamp()
    except ValueError:
        return None


def _channel_kind(doc: dict) -> tuple[str, str | None]:
    ctype = str(doc.get("channel", {}).get("type", ""))
    if "DirectGroup" in ctype or ctype == "Group":
        return "groupdm", None
    if "Direct" in ctype:
        return "dm", None
    guild_id = str(doc.get("guild", {}).get("id", "0"))
    if guild_id and guild_id != "0":
        return "guild", guild_id
    return "other", None


def parse(export_dir: str, owner_user_id: str | None):
    """Yield (records, meta) for a directory of DCE JSON channel exports."""
    meta = make_meta("discord_dce")
    records = []

    root = os.path.expanduser(export_dir)
    if not os.path.isdir(root):
        warn(meta, f"not a directory: {root}")
        return records, meta
    if not owner_user_id:
        warn(meta, "owner.discord_user_id not configured; cannot separate "
                   "owner messages — nothing will be kept")

    owner_id = str(owner_user_id) if owner_user_id else None

    for dirpath, _dirs, files in os.walk(root):
        for name in sorted(files):
            if not name.endswith(".json"):
                continue
            path = os.path.join(dirpath, name)
            try:
                with open(path, encoding="utf-8") as f:
                    doc = json.load(f)
            except (json.JSONDecodeError, OSError) as e:
                warn(meta, f"unreadable {name}: {e}")
                continue
            if "messages" not in doc or "channel" not in doc:
                warn(meta, f"not a DCE export: {name}")
                continue

            kind, guild_id = _channel_kind(doc)
            chan_id = str(doc.get("channel", {}).get("id", name))
            channel_key = f"discord:{chan_id}"
            meta["channels"] += 1

            for msg in doc.get("messages", []):
                if msg.get("type") not in _KEEP_TYPES:
                    continue
                meta["total_seen"] += 1
                ts = _parse_ts(msg.get("timestamp"))
                note_ts(meta, ts)

                author = msg.get("author", {}) or {}
                if owner_id is None or str(author.get("id")) != owner_id:
                    meta["other_side_seen"] += 1
                    continue

                text = (msg.get("content") or "").strip()
                if not text:
                    meta["excluded"] += 1
                    continue

                meta["owner_kept"] += 1
                records.append({
                    "source": "discord", "kind": kind,
                    "channel_key": channel_key, "guild_id": guild_id,
                    "is_owner": True, "ts": ts, "text": text,
                    "native_id": str(msg.get("id")) if msg.get("id") else None,
                })

    return records, meta
