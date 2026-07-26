#!/usr/bin/env python3
"""P1 runner — local-only corpus inspection for Project Pando.

Usage:
    python3 tools/p1/p1_run.py --config p1_config.json
    python3 tools/p1/p1_run.py --config p1_config.json --sample 100
    python3 tools/p1/p1_run.py --selftest

Privacy posture (enforced by construction):
  * stdlib only; nothing here imports a network module or opens a socket;
  * raw exports are read in place and never copied;
  * the aggregate report is written under p1_local/ (gitignored) and is
    committed only after the owner reads it;
  * the hand-inspection sample DOES contain message text and is written only
    under p1_local/ — it must never leave the machine.

Run this on the machine that holds the exports. Do not run it in a cloud
session, and do not point it at data you are not permitted to process there
(e.g. employer-governed content on a personal machine).
"""

from __future__ import annotations

import argparse
import json
import os
import random
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from analysis import classify, dedup, report          # noqa: E402
from analysis.surface import features                 # noqa: E402
from parsers import discord, discord_dce, imessage, mbox_email, twitter  # noqa: E402

LOCAL_DIR = "p1_local"

DEFAULT_THRESHOLDS = {
    "viability_min_messages_per_register": 500,
    "retrieval_high_rate": 0.25,
    "retrieval_low_rate": 0.10,
    "shallow_separation_accuracy": 0.85,
    "short_message_median_words": 12,
}


# --- register assignment -----------------------------------------------------

def assign_register(rec: dict, cfg: dict) -> str | None:
    """Map a record to an owner-defined register label.

    Defaults:
      discord dm/groupdm        -> discord_dm / discord_groupdm
      discord guild             -> discord_public if guild_id in
                                   registers.discord_public_guild_ids
                                   else discord_private
      twitter tweet/reply       -> twitter_public
      twitter dm                -> twitter_dm
      imessage dm/group         -> imessage
      email                     -> email_sent
    Overrides: registers.channel_overrides {channel_key: register|null};
    null drops the channel entirely (owner exclusion, §30 spirit).
    """
    regs = cfg.get("registers", {})
    overrides = regs.get("channel_overrides", {})
    if rec["channel_key"] in overrides:
        return overrides[rec["channel_key"]]  # may be None -> excluded

    src, kind = rec["source"], rec["kind"]
    if src == "discord":
        if kind == "dm":
            return "discord_dm"
        if kind == "groupdm":
            return "discord_groupdm"
        if kind == "guild":
            public = set(str(g) for g in regs.get("discord_public_guild_ids", []))
            return "discord_public" if str(rec.get("guild_id")) in public else "discord_private"
        return "discord_other"
    if src == "twitter":
        return "twitter_dm" if kind == "dm" else "twitter_public"
    if src == "imessage":
        return "imessage"
    if src == "email":
        return "email_sent"
    return None


# --- pipeline ----------------------------------------------------------------

def parse_all(cfg: dict):
    sources = cfg.get("sources", {})
    all_records, metas = [], []

    if "discord" in sources:
        recs, meta = discord.parse(sources["discord"]["path"])
        all_records += recs
        metas.append(meta)
    if "discord_chat_exporter" in sources:
        recs, meta = discord_dce.parse(
            sources["discord_chat_exporter"]["path"],
            cfg.get("owner", {}).get("discord_user_id"),
        )
        all_records += recs
        metas.append(meta)
    if "imessage" in sources:
        recs, meta = imessage.parse(sources["imessage"]["path"])
        all_records += recs
        metas.append(meta)
    if "twitter" in sources:
        recs, meta = twitter.parse(sources["twitter"]["path"])
        all_records += recs
        metas.append(meta)
    if "email_mbox" in sources:
        recs, meta = mbox_email.parse(
            sources["email_mbox"]["path"],
            cfg.get("owner", {}).get("email_addresses", []),
        )
        all_records += recs
        metas.append(meta)

    # The same Discord channel may be captured by both the official package
    # and a DCE export; native message IDs make the overlap removable.
    seen_native: set[tuple[str, str]] = set()
    deduped, dropped = [], 0
    for rec in all_records:
        nid = rec.get("native_id")
        if rec["source"] == "discord" and nid:
            key = (rec["channel_key"], nid)
            if key in seen_native:
                dropped += 1
                continue
            seen_native.add(key)
        deduped.append(rec)
    if dropped:
        print(f"  cross-source dedup: dropped {dropped} duplicate discord messages")
    return deduped, metas


def analyze(records: list[dict], cfg: dict):
    thresholds = {**DEFAULT_THRESHOLDS, **cfg.get("thresholds", {})}
    analysis_cfg = cfg.get("analysis", {})
    cap = analysis_cfg.get("per_register_cap", 1200)
    near_j = analysis_cfg.get("near_dup_jaccard", 0.6)

    by_register: dict[str, list[dict]] = {}
    for rec in records:
        reg = assign_register(rec, cfg)
        if reg:
            by_register.setdefault(reg, []).append(rec)
    for recs in by_register.values():
        recs.sort(key=lambda r: (r["ts"] is None, r["ts"] or 0.0))

    registers, dedup_stats, feature_cache = {}, {}, {}
    for reg, recs in by_register.items():
        texts = [r["text"] for r in recs]
        rows = [features(t) for t in texts]
        feature_cache[reg] = texts
        registers[reg] = report.register_summary(texts, rows)
        dedup_stats[reg] = dedup.duplicate_stats(texts, near_threshold=near_j)

    pair_results = {}
    pair_min = cfg.get("analysis", {}).get("pair_min_messages", 100)
    labels = sorted(reg for reg, s in registers.items() if s["messages"] >= pair_min)
    for i, a in enumerate(labels):
        for b in labels[i + 1:]:
            print(f"  separating {a} vs {b} ...", flush=True)
            pair_results[f"{a} vs {b}"] = classify.pair_separation(
                feature_cache[a], feature_cache[b], cap=cap)

    threshold_lines = report.evaluate_thresholds(thresholds, registers, dedup_stats)
    return registers, dedup_stats, pair_results, thresholds, threshold_lines, by_register


def write_sample(by_register: dict, n: int, out_path: str, seed: int = 7):
    """Stratified hand-inspection sample. CONTAINS TEXT — p1_local/ only."""
    rng = random.Random(seed)
    regs = [r for r in sorted(by_register) if by_register[r]]
    if not regs:
        return 0
    per = max(1, n // len(regs))
    lines = [
        "# P1 Hand-Inspection Sample — DO NOT COMMIT, DO NOT UPLOAD",
        "",
        "Contains raw message text. Stays in p1_local/ (gitignored).",
        "For each message, note on the scorecard: origin confidence (did I",
        "write this unaided?), quoted/pasted material, register plausibility,",
        "and anything the parsers mangled.",
        "",
    ]
    total = 0
    for reg in regs:
        sample = rng.sample(by_register[reg], min(per, len(by_register[reg])))
        lines.append(f"## {reg}")
        lines.append("")
        for rec in sample:
            total += 1
            lines.append(f"- [{total}] ({rec['channel_key']}) {rec['text']!r}")
        lines.append("")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return total


# --- selftest ----------------------------------------------------------------

def _fixture_dir() -> str:
    """Build tiny synthetic export fixtures for all four parsers."""
    root = tempfile.mkdtemp(prefix="p1_selftest_")

    # Discord package
    ch = os.path.join(root, "discord", "messages", "c111")
    os.makedirs(ch)
    with open(os.path.join(ch, "channel.json"), "w") as f:
        json.dump({"id": "111", "type": 0, "guild": {"id": "g1", "name": "x"}}, f)
    with open(os.path.join(ch, "messages.json"), "w") as f:
        json.dump([{"ID": "1", "Timestamp": "2025-05-01 12:00:00",
                    "Contents": "lmao yeah that build is cursed"},
                   {"ID": "2", "Timestamp": "2025-05-01 12:05:00",
                    "Contents": "ok actual question tho, who broke ci"}], f)

    # iMessage chat.db
    import sqlite3
    dbp = os.path.join(root, "chat.db")
    conn = sqlite3.connect(dbp)
    conn.executescript("""
        CREATE TABLE message (ROWID INTEGER PRIMARY KEY, date INTEGER,
            is_from_me INTEGER, text TEXT, attributedBody BLOB);
        CREATE TABLE chat (ROWID INTEGER PRIMARY KEY, style INTEGER);
        CREATE TABLE chat_message_join (chat_id INTEGER, message_id INTEGER);
        INSERT INTO chat VALUES (1, 45);
        INSERT INTO message VALUES (1, 700000000000000000, 1,
            'omw, grabbing coffee first', NULL);
        INSERT INTO message VALUES (2, 700000001000000000, 0,
            'sounds good', NULL);
        INSERT INTO chat_message_join VALUES (1, 1), (1, 2);
    """)
    conn.commit()
    conn.close()

    # DiscordChatExporter export (overlaps message ID 2 with the package)
    dce = os.path.join(root, "dce")
    os.makedirs(dce)
    with open(os.path.join(dce, "general.json"), "w") as f:
        json.dump({
            "guild": {"id": "g1", "name": "x"},
            "channel": {"id": "111", "type": "GuildTextChat", "name": "general"},
            "messages": [
                {"id": "2", "type": "Default",
                 "timestamp": "2025-05-01T12:05:00.000+00:00",
                 "content": "ok actual question tho, who broke ci",
                 "author": {"id": "7", "name": "owner", "isBot": False}},
                {"id": "3", "type": "Default",
                 "timestamp": "2025-05-01T12:06:00.000+00:00",
                 "content": "not me, check the pinned runbook",
                 "author": {"id": "8", "name": "friend", "isBot": False}},
                {"id": "4", "type": "Reply",
                 "timestamp": "2025-05-01T12:07:00.000+00:00",
                 "content": "lmao ok fair, reverting now",
                 "author": {"id": "7", "name": "owner", "isBot": False}},
            ],
        }, f)

    # Twitter archive
    tw = os.path.join(root, "twitter", "data")
    os.makedirs(tw)
    with open(os.path.join(tw, "account.js"), "w") as f:
        f.write('window.YTD.account.part0 = '
                + json.dumps([{"account": {"accountId": "42"}}]))
    with open(os.path.join(tw, "tweets.js"), "w") as f:
        f.write('window.YTD.tweets.part0 = ' + json.dumps([
            {"tweet": {"full_text": "Shipping the thing today. Finally.",
                       "created_at": "Wed Oct 10 20:19:24 +0000 2018"}},
            {"tweet": {"full_text": "RT @someone: retweets are not my voice",
                       "created_at": "Wed Oct 10 20:20:24 +0000 2018"}}]))
    with open(os.path.join(tw, "direct-messages.js"), "w") as f:
        f.write('window.YTD.direct_messages.part0 = ' + json.dumps([
            {"dmConversation": {"conversationId": "42-99", "messages": [
                {"messageCreate": {"senderId": "42", "recipientId": "99",
                                   "text": "yo did you see the aspen thing",
                                   "createdAt": "2023-01-05T10:00:00.000Z"}},
                {"messageCreate": {"senderId": "99", "recipientId": "42",
                                   "text": "no?", "createdAt": "2023-01-05T10:01:00.000Z"}}]}}]))

    # mbox
    with open(os.path.join(root, "sent.mbox"), "w") as f:
        f.write("""From owner@example.com Thu Jan  1 00:00:00 2026
From: Owner <owner@example.com>
To: someone@example.com
Date: Thu, 01 Jan 2026 10:00:00 +0000
Subject: Re: schedule
Message-ID: <a@x>

Thursday works for me. I'll send the doc beforehand.

On Wed, someone wrote:
> does thursday work?
""")
    return root


def selftest() -> int:
    root = _fixture_dir()
    cfg = {
        "owner": {"email_addresses": ["owner@example.com"],
                  "discord_user_id": "7"},
        "sources": {
            "discord": {"path": os.path.join(root, "discord")},
            "discord_chat_exporter": {"path": os.path.join(root, "dce")},
            "imessage": {"path": os.path.join(root, "chat.db")},
            "twitter": {"path": os.path.join(root, "twitter")},
            "email_mbox": {"path": os.path.join(root, "sent.mbox")},
        },
        "registers": {"discord_public_guild_ids": ["g1"]},
        "analysis": {"pair_min_messages": 1, "per_register_cap": 50},
    }
    records, metas = parse_all(cfg)
    failures = []

    kept = {m["source"]: m["owner_kept"] for m in metas}
    for src, expect in [("discord", 2), ("discord_dce", 2), ("imessage", 1),
                        ("twitter", 2), ("email", 1)]:
        if kept.get(src) != expect:
            failures.append(f"{src}: expected {expect} owner messages, got {kept.get(src)}")
    two_sided = {m["source"]: m["other_side_seen"] for m in metas}
    if two_sided.get("imessage") != 1 or two_sided.get("twitter") != 1 \
            or two_sided.get("discord_dce") != 1:
        failures.append(f"two-sided counts wrong: {two_sided}")
    n_discord = sum(1 for r in records if r["source"] == "discord")
    if n_discord != 3:  # pkg 1,2 + dce 2,4 → unique 1,2,4
        failures.append(f"cross-source dedup wrong: {n_discord} discord records, expected 3")
    if any("pinned runbook" in r["text"] for r in records):
        failures.append("DCE third-party text retained")
    if any(assign_register(r, cfg) == "discord_private" for r in records):
        failures.append("guild g1 should map to discord_public")
    if any("retweets are not my voice" in r["text"] for r in records):
        failures.append("retweet not excluded")
    if any(">" in r["text"] or "wrote:" in r["text"] for r in records if r["source"] == "email"):
        failures.append("quoted email history not stripped")

    regs, dstats, pairs, thresholds, tlines, by_reg = analyze(records, cfg)
    md = report.render(metas, regs, dstats, pairs, thresholds, tlines, "selftest run")
    for banned in ("cursed", "coffee", "aspen", "Thursday works", "runbook", "reverting"):
        if banned in md:
            failures.append(f"report leaked content: {banned!r}")

    dd = dedup.duplicate_stats(["hello there my friend"] * 3 + ["something else entirely now"])
    if dd["exact_prior_dupe_rate"] < 0.4:
        failures.append(f"dedup exact rate wrong: {dd['exact_prior_dupe_rate']}")

    if failures:
        print("SELFTEST FAIL")
        for f in failures:
            print(" -", f)
        return 1
    print("SELFTEST PASS — parsers, register mapping, analyses, and report "
          "content-leak checks all green.")
    return 0


# --- main --------------------------------------------------------------------

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", help="path to p1_config.json")
    ap.add_argument("--sample", type=int, default=0,
                    help="also write a hand-inspection sample of N messages (local only)")
    ap.add_argument("--selftest", action="store_true",
                    help="run the synthetic end-to-end selftest (no real data needed)")
    args = ap.parse_args()

    if args.selftest:
        return selftest()
    if not args.config:
        ap.error("--config is required (or use --selftest)")

    with open(args.config, encoding="utf-8") as f:
        cfg = json.load(f)

    os.makedirs(LOCAL_DIR, exist_ok=True)

    print("Parsing sources ...", flush=True)
    records, metas = parse_all(cfg)
    for m in metas:
        print(f"  {m['source']}: kept {m['owner_kept']} owner messages "
              f"({m['total_seen']} seen, {len(m['warnings'])} warnings)")

    print("Analyzing ...", flush=True)
    regs, dstats, pairs, thresholds, tlines, by_reg = analyze(records, cfg)

    out = os.path.join(LOCAL_DIR, "p1_report.md")
    md = report.render(metas, regs, dstats, pairs, thresholds, tlines,
                       "Review before committing; content-free by design.")
    with open(out, "w", encoding="utf-8") as f:
        f.write(md)
    print(f"\nAggregate report: {out}")
    print("Review it, then copy into docs/ and commit deliberately if you "
          "want it in the repo.")

    if args.sample:
        spath = os.path.join(LOCAL_DIR, "hand_inspection_sample.md")
        n = write_sample(by_reg, args.sample, spath)
        print(f"Hand-inspection sample ({n} messages, CONTAINS TEXT): {spath}")
        print("This file must never leave this machine.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
