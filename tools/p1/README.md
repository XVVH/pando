# P1 Toolkit — local corpus inspection

Probe P1 from the [critical review](../../docs/project-pando_critical-review.md)
(§4.2): open real exports, measure what's actually there, and evaluate the
predeclared thresholds — before any Phase -1 protocol work.

## Privacy posture

- **Runs only on the machine that holds your exports.** Never in a cloud
  session, never on data you aren't permitted to process on that machine.
- **Stdlib-only Python 3.10+.** No pip installs, no network imports. Small
  enough to audit in one sitting; please do.
- Raw exports are read in place. All output goes to `p1_local/` (gitignored).
- The aggregate report (`p1_local/p1_report.md`) is content-free by design and
  is the only artifact meant to be committed — after you read it.
- The hand-inspection sample (`--sample`) **contains message text** and must
  never leave the machine.

## Quick start

```bash
# 1. Verify the toolkit works (no real data touched):
python3 tools/p1/p1_run.py --selftest

# 2. Configure:
cp tools/p1/p1_config.example.json p1_config.json   # gitignored
$EDITOR p1_config.json

# 3. Run:
python3 tools/p1/p1_run.py --config p1_config.json --sample 100

# 4. Read p1_local/p1_report.md, fill one scorecard per source
#    (tools/p1/scorecard_template.md), then commit report + scorecards
#    deliberately if you want them in the repo.
```

## Getting the exports

| Source | How | Latency | Notes |
|---|---|---|---|
| Discord | User Settings → Data & Privacy → Request all of my data | days (sometimes weeks) — **request first** | Package contains only YOUR messages |
| Discord (DCE) | [DiscordChatExporter](https://github.com/Tyrrrz/DiscordChatExporter) → JSON, one file per channel | minutes per channel | Both sides included. Bot token = ToS-clean for servers where you can add a bot; user token = self-botting, a dated owner decision per the P1 protocol. Set `owner.discord_user_id` in config. |
| iMessage | `cp ~/Library/Messages/chat.db ~/pando-exports/imessage/` | instant | Grant terminal Full Disk Access first; copy, don't read live |
| Twitter/X | Settings → Your account → Download an archive | ~24h | Includes DMs, both sides |
| Gmail | takeout.google.com → Mail → Sent | hours–1 day | Point config at the Sent mbox |

Configuring both Discord sources is safe: overlapping channels are deduplicated
by native message ID before analysis.

## What it measures

1. **Per-source parse health** — counts, date ranges, two-sided coverage,
   parser warnings (feeds the §69 scorecard).
2. **Per-register surface profile** — length quantiles, punctuation, casing,
   contractions, emoji/emote rates.
3. **Near-duplicate rates** — chronological exact/near prior-duplicate rates
   per register (sizes the retrieve-and-edit opportunity, H2-0).
4. **Register separation** — pairwise logistic regression on content-blind
   surface features, with a content-word control classifier to flag topic
   confounding. Accuracies only; content vocabulary is never written out.
5. **Threshold evaluation** — the predeclared P1 thresholds, auto-checked.

Expect the parsers to need small adjustments: they are written against known
export formats as of mid-2026 and export formats drift. Warnings in the report
tell you where. `--selftest` fabricates synthetic fixtures for all four
formats and verifies parsing, register mapping, quote-stripping, retweet
exclusion, and that the report leaks no message content.
