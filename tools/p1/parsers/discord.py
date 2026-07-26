"""Parser for the official Discord data package ("Download my data").

Expected layout (vintages vary; both are handled):
    package/messages/index.json                  {channel_id: "name"}   (optional)
    package/messages/c<ID>/channel.json          channel metadata
    package/messages/c<ID>/messages.json         [{ID, Timestamp, Contents, ...}]
      -- or --
    package/messages/c<ID>/messages.csv          ID,Timestamp,Contents,Attachments

Every message in the package is owner-authored (Discord only returns your own
messages), so two-sided coverage from this source is structurally zero — that is
a finding, not a parser defect.
"""

from __future__ import annotations

import csv
import json
import os
from datetime import datetime, timezone

from .common import make_meta, note_ts, warn

_DM_TYPES = {1, "1", "DM", "dm"}
_GROUP_DM_TYPES = {3, "3", "GROUP_DM", "group_dm"}


def _parse_ts(raw):
    if not raw:
        return None
    raw = str(raw).strip().replace("Z", "+00:00")
    for fmt in (None, "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M:%S.%f"):
        try:
            if fmt is None:
                dt = datetime.fromisoformat(raw)
            else:
                dt = datetime.strptime(raw, fmt)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            return dt.timestamp()
        except ValueError:
            continue
    return None


def _channel_kind(chan_meta: dict) -> tuple[str, str | None]:
    """Return (kind, guild_id)."""
    guild = chan_meta.get("guild")
    if isinstance(guild, dict) and guild.get("id"):
        return "guild", str(guild["id"])
    ctype = chan_meta.get("type")
    if ctype in _DM_TYPES:
        return "dm", None
    if ctype in _GROUP_DM_TYPES:
        return "groupdm", None
    return "other", None


def _iter_channel_messages(folder: str, meta: dict):
    jpath = os.path.join(folder, "messages.json")
    cpath = os.path.join(folder, "messages.csv")
    if os.path.exists(jpath):
        try:
            with open(jpath, encoding="utf-8") as f:
                for row in json.load(f):
                    yield row.get("ID") or row.get("id"), \
                        row.get("Timestamp") or row.get("timestamp"), \
                        row.get("Contents") or row.get("contents") or ""
        except (json.JSONDecodeError, OSError) as e:
            warn(meta, f"unreadable {jpath}: {e}")
    elif os.path.exists(cpath):
        try:
            with open(cpath, encoding="utf-8", newline="") as f:
                for row in csv.DictReader(f):
                    yield row.get("ID"), row.get("Timestamp"), row.get("Contents") or ""
        except (csv.Error, OSError) as e:
            warn(meta, f"unreadable {cpath}: {e}")


def parse(package_path: str):
    """Yield (records, meta) for a Discord data package root or its messages/ dir."""
    meta = make_meta("discord")
    records = []

    root = os.path.expanduser(package_path)
    msgdir = root
    if os.path.isdir(os.path.join(root, "messages")):
        msgdir = os.path.join(root, "messages")
    if not os.path.isdir(msgdir):
        warn(meta, f"not a directory: {msgdir}")
        return records, meta

    for entry in sorted(os.listdir(msgdir)):
        folder = os.path.join(msgdir, entry)
        if not os.path.isdir(folder):
            continue
        chan_meta = {}
        cj = os.path.join(folder, "channel.json")
        if os.path.exists(cj):
            try:
                with open(cj, encoding="utf-8") as f:
                    chan_meta = json.load(f)
            except (json.JSONDecodeError, OSError) as e:
                warn(meta, f"unreadable {cj}: {e}")
        kind, guild_id = _channel_kind(chan_meta)
        channel_key = "discord:" + (str(chan_meta.get("id")) or entry)

        seen_any = False
        for mid, raw_ts, text in _iter_channel_messages(folder, meta):
            seen_any = True
            meta["total_seen"] += 1
            text = (text or "").strip()
            if not text:
                meta["excluded"] += 1
                continue
            ts = _parse_ts(raw_ts)
            note_ts(meta, ts)
            meta["owner_kept"] += 1
            records.append({
                "source": "discord", "kind": kind, "channel_key": channel_key,
                "guild_id": guild_id, "is_owner": True, "ts": ts, "text": text,
                "native_id": str(mid) if mid else None,
            })
        if seen_any:
            meta["channels"] += 1

    return records, meta
