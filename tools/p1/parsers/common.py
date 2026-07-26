"""Shared record shape and parser utilities.

A record is a plain dict:
    source       str   'discord' | 'imessage' | 'twitter' | 'email'
    kind         str   parser-specific sub-kind (dm, groupdm, guild, tweet, ...)
    channel_key  str   opaque local identifier for the conversation/channel
    guild_id     str|None  discord only
    is_owner     bool  True for owner-authored (only owner text is retained)
    ts           float|None  unix epoch seconds
    text         str   message text ('' for non-owner records)

Parsers retain text ONLY for owner-authored messages. Non-owner messages are
counted (for two-sided-coverage stats) but their text is dropped at parse time.
Nothing in this toolkit opens a network connection.
"""

from __future__ import annotations


def make_meta(source: str) -> dict:
    return {
        "source": source,
        "total_seen": 0,
        "owner_kept": 0,
        "other_side_seen": 0,
        "skipped": 0,
        "excluded": 0,          # e.g. retweets, empty bodies
        "first_ts": None,
        "last_ts": None,
        "channels": 0,
        "warnings": [],
    }


def note_ts(meta: dict, ts) -> None:
    if ts is None:
        return
    if meta["first_ts"] is None or ts < meta["first_ts"]:
        meta["first_ts"] = ts
    if meta["last_ts"] is None or ts > meta["last_ts"]:
        meta["last_ts"] = ts


def warn(meta: dict, msg: str, cap: int = 20) -> None:
    if len(meta["warnings"]) < cap:
        meta["warnings"].append(msg)
    elif len(meta["warnings"]) == cap:
        meta["warnings"].append("... further warnings suppressed")
