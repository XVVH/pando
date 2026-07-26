# P1 Protocol — Export Inspection and Corpus Reality Check

> **Status:** predeclared 2026-07-26, before any export was opened.
> **Role:** first probe from the [critical review](project-pando_critical-review.md) §4.2. Runs before all Phase -1 protocol work.
> **Tooling:** `tools/p1/` (local-only, stdlib-only; see its README).
> **Ledger:** time spent on P1 — export requests, runs, hand inspection, scorecards — is recorded under `research_protocol` in the operational cost ledger.

## Decisions P1 drives

1. **H2 fundability** — does at least one source provide enough owner-authored
   text, in ≥2 materially different registers, at acceptable origin confidence?
2. **Retrieval opportunity (H2-0 sizing)** — how repetitive is routine writing?
3. **Shallow vs. deep voice** — do registers separate on content-blind surface
   features alone?

P1 does not build anything durable. Its outputs are one aggregate report, one
scorecard per source, and updated weights on the P2/P5 probes.

## Sources in scope

| Source | Registers expected | Known limitation accepted going in |
|---|---|---|
| Discord data package | discord_private, discord_public, discord_dm, discord_groupdm | Owner messages only; two-sided coverage structurally zero. Sufficient for all three P1 measurements; insufficient for an eventual Tropism corpus. |
| iMessage (chat.db copy) | imessage | Body decoding for newer macOS rows is best-effort. |
| Twitter/X archive | twitter_public, twitter_dm | DMs include both sides — primary two-sided source alongside iMessage. |
| Gmail Sent (mbox) | email_sent | Sparse; treated as a weak formal anchor, not an H2 pillar. |
| **Webex (work)** | — | **Excluded from P1.** Employer-governed content is not processed on personal machines (spec §23 flags employer communication as questionable for personal processing; §69 makes the professional register optional; §34.1's restricted-environment route exists if ever wanted, and even the aggregates-only in-situ variant requires explicit employer-policy clarity first). Having a technical means of export does not change this. |

## Procedure

1. **Request exports first** (Discord latency is the long pole; days). File all
   requests before any other P1 work.
2. Run `python3 tools/p1/p1_run.py --selftest` to verify the toolkit.
3. Copy `p1_config.example.json` → `p1_config.json`; fill in paths, owner email
   addresses, and the public-guild ID list. Adjust thresholds below **only
   before the first real run**, and date any change here.
4. Run with `--sample 100`; read the aggregate report; hand-inspect the sample
   against `tools/p1/scorecard_template.md` (one scorecard per source). The
   hand pass focuses on what no script can judge: origin confidence (which
   periods were already AI-assisted?), quoted/pasted material the parser
   missed, and register mislabels.
5. Review `p1_local/p1_report.md` (content-free by design), then copy it to
   `docs/p1-results/` and commit it together with the filled scorecards.
   Raw exports, `p1_config.json`, and the hand-inspection sample never leave
   the machine and never enter the repo (enforced by `.gitignore`).

## Predeclared thresholds (dated 2026-07-26)

| Signal | Threshold | Consequence |
|---|---|---|
| **Viability floor** | ≥2 registers with ≥500 owner-authored messages each, spanning ≥6 months, at acceptable origin confidence (hand-pass judgment) | Pass → H2 fundable from history. Fail → H2 falls back to prospective collection per spec §66.1; Phase 1 records a data-availability constraint. |
| **Retrieval signal** | Near-prior-duplicate rate (J≥0.6) ≥25% in any routine register | H2-0 (retrieve-and-edit) is promoted to a primary condition for that register, not a baseline. |
| | ≤10% | Retrieval remains the honest baseline only. |
| **Shallow signal** | Surface-only pairwise classifier ≥85% accuracy (vs. majority baseline) | Deterministic-transform arm is promoted in P2; the generative requirement for manner shrinks. |
| | Near majority baseline | Voice is deep; the generative bet strengthens. |
| **Topic confound** | Content-word control accuracy exceeds surface accuracy by >5 points | Register labels are topic-confounded; interpret separation cautiously and note for Phase 3's nuisance controls. |
| **Length signal** | Median routine message <12 words | The intent-entry overhead concern (P4) upgrades from concern to presumption; -1C interaction design must be at most a few seconds per message. |

Threshold edits after first contact with real data require a dated note here
explaining what was learned — in the spirit of spec D14, without the ceremony.

## Explicit non-goals

- No normalization store, no event schema, no partitions, no holdout — that is
  Phase 1 machinery and P1 must not grow it.
- No third-party text retained: parsers drop non-owner message content at
  parse time; only counts survive.
- No user-token Discord capture without a dated owner decision (see amendment
  2026-07-26 below).
- No Webex, per above.

## Amendment 2026-07-26 — scoped Discord ingest, token routes distinguished

The original non-goal ("no DiscordChatExporter or token-based capture")
conflated two routes with different standings. Refined before any capture ran:

- **Bot-token ingest is acceptable and in scope.** A bot added to a server
  (requires Manage Server there) reads channel history through the sanctioned
  API. This is ToS-clean, covers the owner's private servers, and — unlike the
  official package — captures both sides. Owner messages from it may feed P1;
  third-party text is dropped at parse time as with every source.
- **User-token ingest remains a dated owner decision, not a default.**
  Automating a user account is self-botting under Discord ToS (account-risk).
  It is the only route to two-sided DM history and to servers where no bot can
  be added. P1 does not need it: P1's measurements use owner messages only,
  and two-sided coverage comes from iMessage and Twitter DMs. If later phases
  justify it, the decision is recorded here with a date before capture.
- OAuth2 bearer tokens are a dead end for history reads (no applicable scope)
  and are not a route.
- The toolkit's `discord_chat_exporter` source parses DCE JSON regardless of
  which token produced it; capture-method choice stays with the owner.
  Overlap with the official package is removed by native message ID.

## Outputs

- [ ] Export requests filed (dated: ______)
- [ ] Selftest pass on the analysis machine
- [ ] Aggregate report reviewed and committed to `docs/p1-results/`
- [ ] One filled scorecard per source committed
- [ ] Threshold evaluation section reviewed; P2/P5 weights updated in a short
      dated note appended to this file
- [ ] Ledger entries recorded (`research_protocol`)
