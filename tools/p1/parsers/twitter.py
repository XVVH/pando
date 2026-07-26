"""Parser for the Twitter/X account archive.

Expected files under the archive root:
    data/account.js           -> owner accountId
    data/tweets.js            -> owner tweets (retweets excluded from voice)
    data/direct-messages.js   -> DM conversations, BOTH sides included

Files are JS assignments: `window.YTD.<name>.part0 = [ ... ]`. Multi-part
archives (tweets-part1.js etc.) are handled.
"""

from __future__ import annotations

import glob
import json
import os
from datetime import datetime, timezone

from .common import make_meta, note_ts, warn


def _load_ytd(path: str, meta: dict):
    """Load a window.YTD.*.partN = [...] file; return the list (or [])."""
    try:
        with open(path, encoding="utf-8") as f:
            raw = f.read()
        eq = raw.find("=")
        if eq == -1:
            warn(meta, f"no assignment in {os.path.basename(path)}")
            return []
        return json.loads(raw[eq + 1:])
    except (OSError, json.JSONDecodeError) as e:
        warn(meta, f"unreadable {os.path.basename(path)}: {e}")
        return []


def _tweet_ts(raw):
    if not raw:
        return None
    try:
        return datetime.strptime(raw, "%a %b %d %H:%M:%S %z %Y").timestamp()
    except ValueError:
        try:
            dt = datetime.fromisoformat(str(raw).replace("Z", "+00:00"))
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            return dt.timestamp()
        except ValueError:
            return None


def parse(archive_path: str):
    """Yield (records, meta) for a Twitter/X archive root."""
    meta = make_meta("twitter")
    records = []

    root = os.path.expanduser(archive_path)
    datadir = os.path.join(root, "data") if os.path.isdir(os.path.join(root, "data")) else root

    owner_id = None
    for path in glob.glob(os.path.join(datadir, "account*.js")):
        for item in _load_ytd(path, meta):
            acct = item.get("account", item)
            if acct.get("accountId"):
                owner_id = str(acct["accountId"])
    if owner_id is None:
        warn(meta, "accountId not found; DM ownership cannot be resolved")

    # Tweets --------------------------------------------------------------
    for path in sorted(glob.glob(os.path.join(datadir, "tweets*.js"))) or \
                sorted(glob.glob(os.path.join(datadir, "tweet*.js"))):
        for item in _load_ytd(path, meta):
            tw = item.get("tweet", item)
            meta["total_seen"] += 1
            text = (tw.get("full_text") or tw.get("text") or "").strip()
            if not text or text.startswith("RT @"):
                meta["excluded"] += 1
                continue
            ts = _tweet_ts(tw.get("created_at"))
            note_ts(meta, ts)
            kind = "reply" if tw.get("in_reply_to_status_id_str") else "tweet"
            meta["owner_kept"] += 1
            records.append({
                "source": "twitter", "kind": kind, "channel_key": "twitter:public",
                "guild_id": None, "is_owner": True, "ts": ts, "text": text,
            })

    # DMs -----------------------------------------------------------------
    dm_convos = set()
    for path in sorted(glob.glob(os.path.join(datadir, "direct-message*.js"))):
        for item in _load_ytd(path, meta):
            convo = item.get("dmConversation", {})
            cid = convo.get("conversationId", "unknown")
            dm_convos.add(cid)
            for msg in convo.get("messages", []):
                mc = msg.get("messageCreate")
                if not mc:
                    continue
                meta["total_seen"] += 1
                ts = _tweet_ts(mc.get("createdAt"))
                note_ts(meta, ts)
                if owner_id is None or str(mc.get("senderId")) != owner_id:
                    meta["other_side_seen"] += 1
                    continue
                text = (mc.get("text") or "").strip()
                if not text:
                    meta["excluded"] += 1
                    continue
                meta["owner_kept"] += 1
                records.append({
                    "source": "twitter", "kind": "dm",
                    "channel_key": f"twitter:dm:{cid}",
                    "guild_id": None, "is_owner": True, "ts": ts, "text": text,
                })

    meta["channels"] = 1 + len(dm_convos)
    return records, meta
