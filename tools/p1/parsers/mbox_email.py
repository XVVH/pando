"""Parser for mbox email exports (e.g. Google Takeout).

Point it at a Sent-mail mbox for best results; with a full-mailbox mbox,
ownership is decided by matching the From header against the configured owner
addresses. Quoted history, forwarded blocks, and signatures are stripped
best-effort so that only fresh owner-typed text is retained. Each email body
becomes one record — emails are documents, not chat messages, and the report
treats the register accordingly.
"""

from __future__ import annotations

import mailbox
import os
import re
from email.utils import parseaddr, parsedate_to_datetime

from .common import make_meta, note_ts, warn

_QUOTE_INTRO = re.compile(
    r"^(On .{0,200} wrote:|-{2,}\s*Original Message\s*-{2,}|"
    r"-{2,}\s*Forwarded message\s*-{2,}|From:\s.+)$",
    re.IGNORECASE,
)
_SIG_MARK = re.compile(r"^--\s*$")


def _strip_quotes(body: str) -> str:
    out = []
    for line in body.splitlines():
        if _QUOTE_INTRO.match(line.strip()) or _SIG_MARK.match(line):
            break  # everything below is history/signature
        if line.lstrip().startswith(">"):
            continue
        out.append(line)
    return "\n".join(out).strip()


def _plain_body(msg) -> str | None:
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == "text/plain" and "attachment" not in str(
                part.get("Content-Disposition", "")
            ):
                try:
                    payload = part.get_payload(decode=True)
                    charset = part.get_content_charset() or "utf-8"
                    return payload.decode(charset, errors="replace")
                except (LookupError, TypeError):
                    continue
        return None
    try:
        payload = msg.get_payload(decode=True)
        if payload is None:
            return None
        charset = msg.get_content_charset() or "utf-8"
        return payload.decode(charset, errors="replace")
    except (LookupError, TypeError):
        return None


def parse(mbox_path: str, owner_addresses: list[str] | None = None):
    """Yield (records, meta) for an mbox file."""
    meta = make_meta("email")
    records = []
    owners = {a.lower().strip() for a in (owner_addresses or []) if a.strip()}

    path = os.path.expanduser(mbox_path)
    if not os.path.exists(path):
        warn(meta, f"not found: {path}")
        return records, meta
    if not owners:
        warn(meta, "no owner email addresses configured; ownership unresolvable")

    threads = set()
    try:
        box = mailbox.mbox(path)
    except OSError as e:
        warn(meta, f"unreadable mbox: {e}")
        return records, meta

    for msg in box:
        meta["total_seen"] += 1
        _, from_addr = parseaddr(str(msg.get("From", "")))
        is_owner = from_addr.lower() in owners

        ts = None
        try:
            dt = parsedate_to_datetime(str(msg.get("Date", "")))
            if dt is not None:
                ts = dt.timestamp()
        except (TypeError, ValueError):
            pass
        note_ts(meta, ts)

        thread = str(msg.get("References", "") or msg.get("In-Reply-To", "")
                     or msg.get("Message-ID", "")).split()[:1]
        threads.add(thread[0] if thread else f"solo:{meta['total_seen']}")

        if not is_owner:
            meta["other_side_seen"] += 1
            continue

        body = _plain_body(msg)
        if body is None:
            meta["skipped"] += 1
            continue
        fresh = _strip_quotes(body)
        if not fresh:
            meta["excluded"] += 1
            continue

        meta["owner_kept"] += 1
        records.append({
            "source": "email", "kind": "email", "channel_key": "email:sent",
            "guild_id": None, "is_owner": True, "ts": ts, "text": fresh,
        })

    meta["channels"] = len(threads)
    return records, meta
