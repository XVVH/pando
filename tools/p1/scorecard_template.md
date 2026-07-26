# P1 Source Scorecard — <SOURCE NAME>

> One per source. Fill from the aggregate report plus the hand-inspection
> sample (`p1_run.py --sample 100`). Qualitative fields are judgment calls —
> that is the point of the hand pass. Keep answers content-free so the filled
> scorecard can be committed.

Criteria follow spec §69 (Phase 1 source viability).

| # | Criterion | Rating (good / partial / poor / absent) | Notes (content-free) |
|---|---|---|---|
| 1 | Owner-authored volume | | messages kept, from report |
| 2 | Time span and recency | | date range, from report |
| 3 | Reply/thread fidelity | | does the export preserve who-replied-to-what? |
| 4 | Addressee resolution | | can you tell who you were talking to? |
| 5 | Venue/exposure metadata | | channel type, public/private distinguishable? |
| 6 | Edits, deletions, reactions, emotes | | present in export at all? |
| 7 | Two-sided turn coverage | | other_side_seen from report; zero for Discord package |
| 8 | Register coverage | | which of your registers live here? |
| 9 | Stable native IDs | | usable for dedup/merge later? |
| 10 | Quote/attachment separability | | is quoted or pasted material distinguishable from your text? |
| 11 | Origin / AI-assistance confidence | | from hand pass: which periods are suspect? |
| 12 | Identity-compartment fit | | does this source cleanly belong to one compartment? |
| 13 | Import complexity | | parser warnings, manual fixes needed |

## Hand-inspection notes (content-free)

- Sampled N messages on DATE.
- Fraction that were genuinely owner-typed, unaided (estimate): __
- Fraction with quoted/pasted/template material the parser missed: __
- Registers observed that the default mapping mislabels: __
- Anything that would corrupt a voice corpus (bots, shared accounts, ...): __

## Verdict

- Fundable for H1/H2? (yes / partial / no): __
- Best register(s) this source anchors: __
- Blocking issues before Phase 1 ingest would be viable: __
