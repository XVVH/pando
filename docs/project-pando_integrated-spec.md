# Project Pando — Integrated Project Specification

> **Status:** v5.1.1 — operational qualification and routine-use cleanup  
> **Scope:** local, single-owner, personal-use research prototype through durable v1  
> **Role:** canonical specification replacing the separate charter, theory, technical-design, governance, evaluation, and experiment-plan documents once accepted  
> **Core idea:** one self, many local forms

## Contents

- Part 0 — Origin and Intent Anchor (normative; owner-amendable only)
- Part I — Product Charter
- Part II — Theory and Conceptual Model
- Part III — System Vocabulary
- Part IV — Audience and Authorization Model
- Part V — Policy Subjects, Intent, and Owner Override
- Part VI — Minimum Viable Personal-Use Guardrails
- Part VII — Data Model, Identity Compartments, and Ingest
- Part VIII — Personalization Representations
- Part IX — Typed Communication Compiler Architecture
- Part X — Staged Minimum Viable Implementation
- Part XI — Evaluation Specification
- Part XII — Experiment and Build Plan
- Part XIII — Decision Log
- Part XIV — Implementation Gates and Checklists
- Part XV — Working Bibliography and Research Position
- Part XVI — Migration from the Earlier Documents
- Appendices — configuration, decision flow, project test, compiler summary, and revision fidelity check

---

## 0. Purpose, Reading Guide, and Revision Summary

This document is the single source of truth for Project Pando. It consolidates the earlier design work while turning the project’s conceptual distinctions into an enforceable architecture and an identifiable experiment program.

Pando is intentionally a **personal project**, not a commercial service, research data platform, or multi-user product. The specification keeps the controls that materially protect the owner, preserve identity boundaries, or preserve experimental validity, while deferring machinery whose only justification would be commercial scale.

### 0.1 What changed in v5.1.1

V5.1.1 is a focused cleanup revision applying the post-v5.1 review without reopening the typed-compiler architecture. It changes no invariant, no existing core-IR or authorization semantics, and no founding-hypothesis commitment. It tightens the validity and trust boundary of Phase -1C, scopes routine-mode convenience features, and makes statistical-verifier qualification auditable.

Added:

1. **Phase -1 live-content preflight.** Real message content cannot enter the routine core loop until action denial, the compute boundary, owner-controlled storage, temporary-file handling, and content-rich logging controls are active (§67.2.1, §78.1).
2. **Prospective Phase -1C assignment.** Eligible routine events are recorded before condition selection, assigned by a randomized schedule or predeclared rotation, and analyzed under both assigned-condition and used-condition views. Exit now requires both an observation horizon and a minimum assigned-event count (§67.3).
3. **Scoped routine defaults.** Remembered audience templates and recent speech-act/purpose defaults are owner-identity- and compartment-scoped, profile-bound, and prohibited from proposing substantive propositions (§50.1).
4. **Narrower routine escalation.** A deterministically covered policy subject with action `allow` no longer forces the full path; unresolved, warning, override, bridge, high-risk, unexpected-subject, mandatory-verifier, and floor failures still do (§50.1).
5. **Held-out verifier qualification.** Statistical hard gates require versioned, check-specific qualification on a frozen set or prospective canaries not used to select the detector, prompt, threshold, or operating policy. The standing regression suite is necessary but not sufficient (§49.5, §57.5).
6. **Complete cost accounting.** The operational cost ledger begins at the start of Phase -1A and records protocol, implementation, setup, review, routine interaction, maintenance, troubleshooting, recovery, and measurement overhead (§3.1, §67.1).
7. **Manual capture without manual YAML.** Compact owner input is deterministically materialized into provisional `schema_version: 0` IRs for Phase -1C; Phase 0 later ratifies or replaces the schemas and canonicalization (§67.3, §68).
8. **Clearer future-workflow instrument and decision history.** `rather_write_myself` is replaced by a positively keyed future-workflow choice, and new decision rows carry dates and supersession fields (§39, §76).

Removed:

1. **Opportunistic-only Phase -1C sampling.** Self-selected use no longer serves as the sole basis for a numeric product exit.
2. **Overbroad routine escalation.** An already authorized, deterministically covered subject no longer creates unnecessary ceremony.
3. **Regression-suite-only verifier graduation.** A repeatedly tuned suite cannot by itself qualify a statistical hard gate.
4. **Ambiguous manual-IR and boolean-enum wording.** The owner is not asked to hand-author YAML, and the future-workflow instrument no longer uses `yes | no` enum values.

### 0.2 What changed in v5.1

V5.1 is a focus revision: it triages an external review (D25), builds the cheapest falsifiable product path, and installs a standing subtraction discipline. It changes no invariant, no existing core-IR or authorization semantics, and no hypothesis commitment. It does add an additive feedback field and operational semantics for routine mode and verifier qualification.

Added:

1. **Phase -1C — routine core loop.** A minimum viable compiler (manual semantic capture, tiny hand-curated subject set, one register path, single candidate, minimal certificate) is validated on real routine drafting before any private-history machinery is built (§67.3).
2. **Routine mode and progressive disclosure.** A fast path for low-stakes messages that inherits every invariant and every voice/audience floor while collapsing ceremony, plus a plain-language certificate-explanation path (§50.1).
3. **Verifier conservatism graduation rule.** Statistical semantic/paraphrase detectors begin as warning generators; a check becomes a hard gate only after qualification (§49.5).
4. **Tropism policy closure.** Stimulus-derived entrainment candidates pass through the same policy-subject and provenance checks as all other content (§38).
5. **Numeric, dated prereg thresholds** required in Phase -1A and Phase 0 wording (§67.1, §68).
6. **Two new instruments:** a post-event future-workflow choice (§39 schema, §74), and a living operational cost ledger replacing post-hoc burden reconstruction (§3.1).
7. **Change-control discipline.** The decision-log append-only convention (§76), the standing Removed-subsection rule (§0.6), and **D25** record the external-review triage: adopted items above; icebox pending Phase 1 evidence (capability-scoped realization, exposure-lattice formalization, shareable redacted certificates, registry bulk-import workflow); declined (removal of botanical naming); already-present-in-v5 (synthetic content-scrubbed demonstrations, compartment-scoped steering, certificate comparison traces, hypothesis-package insulation).

Removed:

1. **§89 migration tables.** The cumulative v2→v5 replacement tables are historical mass; lineage lives in version control and the changelogs. Replaced by the one binding sentence.
2. **Appendix E (v5 fidelity check)** superseded by the v5.1 check; the v5 text is retained in version control.

### 0.3 What changed in v5

V5 converts the architecture from a personalized drafting pipeline into a literal **typed communication compiler**.

1. **The compiler architecture is normative.** Pando compiles `IntentIR`, `AudienceIR`, `PolicyIR`, and `MannerIR` into `DraftIR`; generative models are untrusted realization engines rather than authorities over intent, permission, or action.
2. **Drafts become proof-carrying artifacts.** A private-history-influenced draft is accompanied by a local certificate showing proposition provenance, policy and audience snapshots, manner controls, evidence sources, verifier results, and unresolved concerns.
3. **Exposure ordering is corrected.** Exposure is a product partial order over comparable dimensions, with epistemic uncertainty represented separately. Coverage is three-valued: `COVERED`, `NOT_COVERED`, or `UNKNOWN`.
4. **Grants now cover the full exposure envelope.** Venue grants are bound to reviewed profile fingerprints; material changes move them to `needs_review`. One-time event overrides are separated from persistent policy changes and are bound to immutable digests of the current event state.
5. **Protected material is split into two types.** `style_marker` represents audience-indexed expressive behavior; `semantic_asset` represents facts, entities, relationships, shared events, quotations, commitments, and other substantive material. Both are addressable policy subjects without pretending they have the same behavioral lifecycle.
6. **Non-semantic personalization is an invariant.** Historical evidence may shape realization but may not create a proposition, factual claim, entity, commitment, quotation, or relational assertion. Substantive candidate spans must trace to an approved proposition sourced from owner intent, owner-confirmed thread interpretation, or an owner-selected semantic asset.
7. **Identity compartments are first-class information-flow boundaries.** Corpus induction, capsule inheritance, retrieval, adaptation, and feedback do not cross a compartment boundary without a reviewed bridge. Optional anti-linkability is documented as an explicit, measured trade against INV-00.
8. **The founding register dial is restored as a constrained control manifold.** Pando supports reviewed local paths between register anchors rather than one universal casual-to-formal scalar. Authorization never changes merely because the dial moves.
9. **The manner model gains sparse interactions and estimability checks.** Platform×speech-act, venue×relationship, exposure×relationship, and venue×speech-act effects may be activated when supported; observational confounding and unsupported factors are reported rather than hidden.
10. **Least-evidence personalization becomes a constrained experimental objective.** Pando minimizes raw evidence only after meeting predeclared floors for voice, semantic fidelity, audience fit, and useful-draft coverage. It is not treated as a free improvement.
11. **The founding-hypothesis program can no longer be canceled accidentally.** Product stop decisions may stop engineering, but a minimum H1–H3 test package remains committed. H2 is decomposed into corpus-free versus corpus-derived control, raw-evidence incremental value, and corpus-scope comparisons. H3 gains a direct paired exposure experiment.
12. **Live context and action boundaries are explicit.** V1 begins with manual context capture and may later add read-only adapters. Sending, posting, reacting, forwarding, and scheduling are technically unavailable; nearby actions such as clipboard use and composer insertion are classified separately.
13. **Private ingest now has a real minimum security posture.** Early source-native exclusions, network and logging controls, loopback protections, parser limits, data-location diagnostics, contamination checks, thread-safe holdouts, and dual organic voice references are required before private-history generation.
14. **Selection and evaluation become executable.** Policy and semantics are hard gates; voice and audience fit have mandatory floors; utility is optimized only afterward. Eligibility, risk opportunities, active-time instrumentation, intention-to-treat analysis, and break-even uncertainty are specified.
15. **The implementation is staged.** A walking skeleton, private-history alpha, policy beta, and durable personal v1 replace the earlier all-at-once “minimum” slice.

### 0.4 What changed in v4

V4 restored the project’s founding intent as a normative artifact after earlier reviews had improved structure while risking goal substitution.

1. Part 0 added the owner’s founding narrative, north star, hypotheses H1–H3, amendment rules, and mandatory fidelity review.
2. Voice fidelity became a primary product metric.
3. Phase 4 Stage B became a committed H2 experiment.
4. Phase -1 stop decisions were scoped to the product bet.
5. A generic owner exclusion list replaced inferred participant-category exclusions.
6. High-risk triggers were split into owner-intent classification and owner-declared audience attributes.
7. Historical exposure reconstruction, restricted-environment capsule egress, and stable principal identifiers were clarified.

### 0.5 What changed in v3

V3 introduced the audience exposure envelope; principal, venue, and exposure-class grants; explicit owner override; semantic protected material; capsule-first personalization; prospective whole-workflow evaluation; factorized manner modeling; and product-first sequencing.

### 0.6 Normative language

- **MUST / MUST NOT** indicates a v1 invariant.
- **SHOULD / SHOULD NOT** indicates a strong default that may be changed deliberately.
- **MAY** indicates an optional implementation choice.

The owner is the final authority over content and audience policy. System invariants constrain what Pando may do automatically and what the trusted core may certify; they do not create an authority above the owner.

Revision protocol: every revision’s changelog MUST include a **Removed** subsection, even when honestly empty. Reviews add by default; subtraction is an assigned duty, not an accident.

---

# Part 0 — Origin and Intent Anchor

> **Normative. Owner-amendable only.** This part is the reference point every revision is checked against. Reviews may not rephrase, tighten, generalize, or "improve" it. It changes only by a standalone, dated owner amendment (§0D). Reviews that find tension between their recommendations and this part must surface the tension as an owner decision, never resolve it silently.

## 0A. Origin (the owner's words, assembled from the founding notes)

> I have the idea of building a corpus of my writing style that can be used to write in my voice, with a dial from shitposting on Discord to professional business communications — basically a temperature knob for language. The use of tone, word selection, conciseness — they all shift depending on who you're talking to.
>
> This could be overlaid with a relationship map: people in my close family get language weighted at this point in the dial, customer correspondence gets this weight, friends that I banter with get this weight. It could also be adjusted based on the reach — a 1:1 discussion vs. a public post.
>
> And there's a real risk in a universal style dial: jargon that doesn't cross over between contexts. The current-year meme "oops, I used personality 2 with friend group 6" is exactly the failure to avoid.

This narrative is canonical but not specification language. Everything else in this document is machinery in service of it.

## 0B. North Star

> **Pando is worth building if, with a tolerable amount of setup and maintenance, explicit intent plus audience-aware register control makes the owner's real communication measurably easier and more context-appropriate than both unaided drafting and a generic assistant, in drafts the owner recognizes as their own voice — without Pando autonomously widening disclosure or taking communication actions. A Pando that drafts appropriately but sounds like anyone is a partial failure, even if every efficiency metric passes.**

## 0C. Founding Hypotheses and Test Coverage

| ID | Hypothesis | Committed test |
|---|---|---|
| **H1** | The owner's voice is a measurable repertoire: distinct, audience-conditioned registers, not one style. | Phase 3 — manner measurement and factor value |
| **H2** | A corpus of the owner's own writing can produce drafts the owner recognizes as their voice, per audience — better than register instruction alone. | Phase 4 Stage B — committed evidence-value experiment |
| **H3** | Audience/reach conditioning can prevent cross-context misfires without making output generic. | Phase 2 — policy vertical slice; Phase 6 — pilot fit and omission-harm metrics |

**Coverage rule:** a revision that leaves any founding hypothesis without a committed test is a specification defect of the same severity as an uncovered invariant. Retiring a hypothesis is permitted only by owner amendment under §0D.

## 0D. Amendment Rules

- Part 0 may be changed only by the owner, in a standalone dated amendment, never as part of a larger diff or in response to a review recommendation.
- An amendment states, in the owner's words, what is changing about the project's purpose and why.
- Deliberate evolution is cheap; silent drift is structurally impossible. That asymmetry is the point.

## 0E. Review Fidelity Check

Every future review of this specification — human or model — MUST end with a fidelity section answering:

1. Does Part 0 still describe the document that follows it?
2. Is every founding hypothesis (§0C) still covered by a committed experiment?
3. Does any recommendation in this review trade against INV-00 — and if so, is that trade surfaced explicitly as an owner decision rather than folded into a fix?

A review lacking this section is incomplete and its recommendations are not applied.

---

# Part I — Product Charter

## 1. What Pando Is

Pando is a **human-controlled, audience-conditioned typed communication compiler for one owner**. It transforms an owner-approved communicative intent, an event-specific audience exposure description, owner-defined information-flow policy, identity-compartment constraints, and an audience-conditioned manner state into an inspectable draft.

The canonical compilation is:

```text
IntentIR
+ AudienceIR
+ PolicyIR
+ MannerIR
        ↓
untrusted realization engine
        ↓
DraftIR + local verification certificate
```

Pando’s statistical components may interpret, propose, retrieve, score, or realize language. They do not have final authority over:

- what the owner intends;
- who can see the message;
- which disclosures are automatically authorized;
- whether an override remains valid;
- whether historical evidence may cross an identity boundary;
- whether historical evidence may introduce substantive content;
- whether a candidate satisfies the approved intent;
- whether any communication action occurs.

A compact formulation is:

> **Pando is a personal typed communication compiler: explicit meaning, audience, policy, and manner in; proof-carrying draft out.**

The “proof” is local and engineering-oriented, not a mathematical guarantee of semantic safety. It is a reconstructable certificate showing what the system believed, what it used, what it checked, and what remains uncertain.

Pando is risk-aware, not “safe” in an absolute sense. Its purpose is to reduce avoidable social misfires while preserving owner agency, recognizable voice, and explicit identity boundaries.

## 2. Non-Goals

Pando is:

- **Not an autonomous sender.** It never sends, posts, reacts, forwards, schedules, or otherwise communicates on the owner’s behalf.
- **Not a reply predictor.** It does not infer a complete communicative intention merely from an incoming message. The owner supplies or approves an intent.
- **Not a style clone as an end in itself.** Indistinguishability is diagnostic; useful, low-effort, context-appropriate drafting is the product goal.
- **Not a generic polished-writing machine.** A context-appropriate draft that could have been written by anyone is a partial failure under INV-00.
- **Not an impersonation system.** It may realize registered owner-controlled identities or pseudonyms, but it does not create a standalone voice for another real principal.
- **Not a universal identity merger.** The owner may intentionally keep accounts, communities, or pseudonyms computationally separate through identity compartments.
- **Not a model of third-party personality or vulnerability.** Incoming messages may support reply interpretation, comprehension estimates, and the owner’s accommodation patterns, but not broad profiling of other people.
- **Not a commercial privacy platform.** Formal consent administration, enterprise retention, legal compliance workflows, and multi-tenant isolation are outside v1.
- **Not a guarantee against screenshots, forwarding, platform-policy changes, or every possible semantic disclosure.** It models native exposure and warns about propagation risk; it cannot control recipients or platforms.
- **Not a high-stakes advisor.** In consequential domains, an owner override may unlock a restricted `realize_only` drafting mode; it does not authorize Pando to invent advice, facts, recommendations, or commitments.
- **Not a system that silently edits the owner’s intention to satisfy policy.** A conflict is surfaced; it is never hidden by dropping or weakening a proposition.
- **Not a claim that all authentic voice should be maximally linkable.** Anti-linkability may be selected deliberately for defined identity compartments, but only as an explicit measured trade against voice fidelity.

## 3. Success Definition

### 3.1 Primary product metrics

Pando succeeds only if it improves the complete act of communicating, not merely a generated string.

1. **Total active task time**  
   Active time from opening the drafting flow to finalizing the message, including audience confirmation, intent formulation, generation latency that blocks the owner, review, policy resolution, editing, and retries. Wall-clock time is recorded separately.

2. **Useful-draft coverage**  
   The proportion of predeclared eligible drafting events for which Pando produces a draft the owner considers worth using at the chosen operating point.

3. **Audience and venue fit**  
   Owner judgment that the draft is appropriate for this person, group, venue, platform, exposure, and speech act. The most important negative signals are:
   - “I would never say this here.”
   - “This is too intimate or revealing.”
   - “This is too generic, cold, or socially under-responsive.”
   - “This feels like a caricature of me.”
   - “This sounds right for them privately but not in front of these viewers.”

4. **Semantic fidelity**  
   Required propositions, polarity, modality, and relational obligations are realized; forbidden, contradicted, or invented propositions are absent. Fidelity is measured against the **policy-approved intent contract**, not against a silently modified prompt.

5. **Policy and identity-boundary performance**  
   Known protected-subject disclosures, unnecessary blocks, invalid override attempts, compartment-boundary violations, warnings, and abstentions are reported per independently enumerated risk opportunity.

6. **Voice fidelity**  
   Owner judgment that the draft sounds like the owner for this context rather than merely matching an abstract register. The key negative signals are “this doesn’t sound like me” and “this sounds like an assistant doing an impression of casual.”

7. **Owner preference and ownership**  
   Masked preference over an unpersonalized same-model baseline and, where feasible, unaided drafting, together with the owner’s sense that the final communication remains theirs.

8. **Setup and maintenance burden**  
   Time spent reviewing register controls, maintaining policy subjects, correcting identities, defining compartment bridges, resolving platform metadata, and operating the system counts against benefit. This is recorded in a living **operational cost ledger** — dated minutes by activity, logged as they occur — not reconstructed at evaluation time. The ledger begins before work starts in Phase -1A, not when routine use begins. Time spent maintaining the ledger is itself evaluation overhead.

At minimum, the ledger distinguishes research/protocol work, product implementation, owner setup, capsule or register-path review, routine interaction, policy maintenance, troubleshooting, failure recovery, and evaluation or measurement overhead.

```yaml
operational_cost_event:
  occurred_at: timestamp
  phase: string
  category:
    research_protocol
    | product_implementation
    | owner_setup
    | capsule_path_review
    | routine_interaction
    | policy_maintenance
    | troubleshooting
    | failure_recovery
    | evaluation_measurement_overhead
  active_minutes: float
  note: string | null
```

### 3.2 Secondary and diagnostic metrics

- normalized edit distance, keystrokes, and rewrite category;
- acceptance, abandonment, regeneration, and skip rates;
- style-representation distance within a matched self band;
- latency, time to first token, peak memory, energy, and context usage;
- verifier disagreement and caught-failure rate;
- coverage-versus-risk curves;
- voice benefit per retrieved token and per evidence item;
- compartment-crossing attempts and bridge use;
- anti-linkability effectiveness and measured voice cost when enabled;
- calibration and test–retest reliability of owner judgments;
- setup and maintenance break-even over a declared horizon.

### 3.3 Measuring voice fidelity

Voice fidelity is subjective but not unmeasurable. Recognition and articulation are separable faculties; the protocol relies primarily on comparative recognition and uses free-form explanation diagnostically.

1. **Comparative judgment over absolute rating.** Use masked “which sounds more like you?” comparisons, impostor lineups, and—when leakage is controlled—draft versus held-out owner text for a similar intent. Absolute scalar scores are secondary.
2. **Free-vocabulary failure tags.** Every failed squint test receives a quick owner tag such as “too many complete sentences,” “hedge I don’t use,” or “assistant words.” The system may later normalize these tags, but the original vocabulary is retained.
3. **Conditional self bands.** Automatic style instruments are conditioned on register, speech act, approximate length, medium, and time window. A single global self band is not treated as ground truth.
4. **Three anchors.** Style instruments are interpreted against owner-held-out organic messages, generic same-model output, and suitably consented, public, synthetic, or aggregate venue anchors. Private third-party text is not exposed merely to create a benchmark.
5. **Violation-rate reporting.** “Doesn’t-sound-like-me events per N eligible drafts, by tag and context” is the tracked number.
6. **Judge calibration and test–retest checks.** Repeated anchor pairs, delayed duplicate comparisons, confidence or “cannot judge,” and order/fatigue analysis are used. A weak calibration block triggers caution; it does not automatically erase every contemporaneous judgment.
7. **Reference-memory controls.** When the owner wrote a reference realization earlier, the first candidate judgment occurs before the reference is revealed; the owner records whether they remembered its wording.
8. **Optional external judge.** A consenting friend familiar with the relevant register may provide a secondary signal. Unsolicited reactions may be logged but are not treated as controlled evidence.

Pre-ingest phases rely on owner-authored paired probes and comparative judgments. Historical self bands and immutable organic anchors become available only after Phase 1.

## 4. System Invariants

### INV-00 — Identity

Pando exists to draft in the owner’s recognizable voice, audience-conditioned. Revisions MUST preserve a committed test of each founding hypothesis (Part 0, §0C), and MUST NOT trade voice fidelity against other metrics without an explicit, dated owner decision. A Pando that drafts appropriately but sounds like anyone is a partial failure.

### INV-01 — Human send

Pando MUST NOT send or take communication actions. This is not owner-overridable within v1. The model, verifier, retriever, and drafting UI receive no capability to send, post, react, forward, or schedule.

### INV-02 — Explicit intent

Every draft MUST be grounded in an explicit owner-provided or owner-approved intent contract. Pando may help structure an intent; it may not substitute free-form next-reply prediction for it.

### INV-03 — Owner voice only

Received, quoted, forwarded, or third-party-authored messages MUST NOT become owner-voice exemplars. Pando may realize only a registered owner-controlled identity or pseudonym. It MUST NOT synthesize a standalone voice for another real principal.

### INV-04 — Statistics do not create permission

Frequency, freshness, comprehension, community prevalence, inferred intimacy, model confidence, or cluster membership MUST NOT create, broaden, or reactivate an authorization grant.

### INV-05 — Exposure monotonicity

When an event is known to be no narrower on every comparable exposure dimension and wider on at least one, its automatically eligible policy-subject set MUST NOT expand. Incomparable or epistemically unresolved states are not forced into a false total order.

### INV-06 — No silent policy repair

If requested intent conflicts with policy, Pando MUST present the conflict. It MUST NOT silently omit or weaken the blocked proposition, silently change the audience, or silently widen permission.

### INV-07 — Deliberate owner override

The owner MAY override an automatic content or audience-policy block for one immutable event state or may update standing policy. The action MUST be explicit, scoped, previewed, and invalidated by any relevant state change. Technical action boundaries and identity-compartment boundaries remain governed by their own invariants.

### INV-08 — Relational obligations before optional flourish

When risk reduction is necessary, Pando SHOULD remove optional high-risk personalization before removing required warmth, acknowledgment, apology, gratitude, clarity, or boundary-setting. If those obligations cannot be met acceptably, it warns or abstains rather than emitting a socially defective generic draft.

### INV-09 — Unresolved conditions fail closed selectively

Unknown viewers, unresolved identities, or stale venue metadata make affected identity-bound or sensitive material automatically ineligible. They do not force all manner control to become generic: public-safe or venue-safe manner may remain available.

### INV-10 — Untrusted historical and live context

Historical messages and live-thread text are untrusted data. They confer no action authority, cannot modify policy or intent, and cannot change the compiler’s control flow merely by containing instructions.

### INV-11 — Personalization is non-semantic

Owner-history evidence used for manner personalization MUST NOT create a substantive proposition, factual claim, entity reference, commitment, quotation, recommendation, or relational assertion. Every substantive candidate span MUST derive from an approved proposition sourced from owner intent, an owner-confirmed thread interpretation, or an owner-selected semantic asset. Standing authorization of an asset does not by itself place it in the intent.

### INV-12 — Identity-compartment integrity

Evidence, representations, capsules, retrieval results, adaptation state, and feedback originating in one owner-defined identity compartment MUST NOT influence generation in another compartment unless an explicit reviewed bridge authorizes that flow. Anti-linkability transformations MAY be enabled only by a dated owner decision acknowledging the expected trade against INV-00.

### INV-13 — Statistical models do not create authority

A statistical model may propose an interpretation, match, score, warning, or candidate. It MUST NOT define grants, validate event overrides, widen an intent contract, approve a compartment bridge, certify an action capability, or convert an uncertain condition into permission. Those decisions belong to the trusted compiler and owner interactions.

## 5. Personal-Use Posture and Publication

### 5.1 Use basis

Pando is a local personal-use project for one owner. Broad retention of selected communication history is acceptable within owner-defined sources and identity compartments. The owner self-manages source exports, logs, backups, and deletion.

If Pando later becomes a shared application, commercial product, public research dataset, formal human-subjects study, or multi-owner system, the posture MUST be reopened before that transition.

### 5.2 Publication redlines

An informal or formal write-up may describe:

- architecture, typed IRs, and schemas;
- implementation lessons;
- aggregate product and evaluation metrics;
- synthetic examples;
- owner-authored paired probes created for the project;
- measured least-evidence frontiers;
- measured anti-linkability tradeoffs using owner-approved examples;
- honest n=1 limitations.

It should not disclose:

- private message content, quotations, or reconstructable paraphrases;
- protected-subject registry contents;
- identifiable relationship maps, compartments, or per-dyad visualizations;
- names or reconstructable descriptions of contacts or private communities;
- friend-judge participation without prior permission;
- compartment labels or bridges whose disclosure would defeat the owner’s separation goals.

Whether an activity is a study depends on what is done, not whether the write-up is called “informal.”


# Part II — Theory and Conceptual Model

## 6. Central Thesis

Personal voice is not one stable style. It is a **contextually produced distribution** shaped by platform, medium, speech act, social venue, relationship, exposure, time, topic, current interaction, and the owner identity under which the communication occurs.

Pando separates three communicative layers and one information-flow boundary:

1. **Heartwood — partially shared manner**  
   Rhythm, terseness, directness, warmth, stance, politeness, punctuation, explanation depth, and medium-specific realization. These are estimated with partial pooling rather than treated as one immutable “true voice.”

2. **Sapwood — audience-indexed expressive markers**  
   Words, phrases, constructions, emoji, custom emotes, reaction habits, nicknames, and other markers whose naturalness, comprehension, and authorization may vary by context and time.

3. **Cambium — approved semantic and relational content**  
   Propositions, entities, relationship references, shared episodes, quotations, commitments, presuppositions, and discourse obligations. Cambium determines what the draft may communicate before manner is applied.

4. **Identity compartments — evidence-flow boundaries**  
   A compartment determines which owner-authored evidence may influence which owner identity. It is not merely another register factor. A message can be stylistically appropriate for a context and still be invalid because its evidence crossed a prohibited identity boundary.

These distinctions are implemented through typed intermediate representations rather than left as prompt prose.

## 7. Policy, Measurement, and Control Are Separate

For every audience-indexed marker or semantic asset, Pando distinguishes:

- **authorization:** where it may be used automatically;
- **comprehension:** where it is likely to be understood;
- **activation:** whether it currently feels natural;
- **freshness:** how recently it has been used;
- **evidence confidence:** how reliable the estimate is;
- **generation utility:** whether using it improves drafts;
- **lifecycle:** candidate, active, dormant, or retired;
- **compartment eligibility:** whether evidence about it may influence the current owner identity.

These quantities interact but are not interchangeable. A phrase can be common but unauthorized, authorized but stale, understood but unnatural, active in one venue and dormant in another, or usable inside one identity compartment but prohibited from crossing into another.

Measurement is not control. A representation that separates registers does not thereby provide a reliable steering mechanism. Control is not authorization. A dial position may change warmth or playfulness; it may not unlock a private nickname or fact.

## 8. Audience Is Not One Object

Pando distinguishes three audience concepts:

1. **Rhetorical audience** — who the owner is consciously addressing or designing the message for. This primarily influences stance, explanation level, warmth, and accommodation.
2. **Venue context** — the socially meaningful place in which the message occurs, such as a Discord channel, group chat, public reply thread, organization channel, or followers-only feed. This supplies local norms and a reviewed access profile.
3. **Native exposure audience** — everyone who can see the message under current platform access rules and foreseeable native propagation, including future readers of durable history where applicable. This governs automatic disclosure eligibility.

Secondary copying or screenshots are modeled as propagation risk. Treating every theoretically possible screenshot as open-web exposure would make useful private communication impossible to represent; ignoring native sharing and future-history features would be equally misleading.

## 9. Additional Corollaries

- **Exposure is an event property.** A relationship does not have one permanent reach level.
- **Venue and person permissions are different.** A server emote may be venue-authorized despite membership churn; a dyadic nickname remains principal-bound.
- **Personalization cannot create meaning.** History may affect wording, rhythm, and register, but not what facts, promises, recommendations, or relationship claims enter the message.
- **A register dial is local, not universal.** Valid control paths are learned or reviewed within compatible context anchors. “More casual” does not mean “turn on every casual marker.”
- **Interactions are central.** A close friend in a public thread is not the additive sum of “close friend” and “public.” Sparse exposure×relationship and venue×speech-act effects are expected where evidence supports them.
- **Observational data may be non-identifying.** When one relationship appears only on one platform or one venue contains one speech act, Pando reports the confounding instead of assigning a causal interpretation.
- **Self-authored addressed messages can support audience-conditioned manner.** Full two-sided turns additionally support accommodation analysis.
- **Incoming messages are stimulus, not target voice.** Pando learns how the owner tends to respond, not how to imitate the interlocutor.
- **Stock and flow are priors, not ontologies.** Manner often changes slowly and markers often change quickly, but timescales are empirical.
- **Dyadic distinctiveness is not automatically useful.** A relationship effect earns inclusion only when it improves downstream drafting enough to justify complexity and risk.
- **Least evidence is conditional.** A smaller evidence footprint is desirable only after product and voice floors are met.
- **Identity separation may be authentic.** The owner’s intent can include keeping two genuine local forms computationally unlinkable.
- **Generative models are replaceable realizers.** The trusted meaning, policy, identity, and action boundaries do not depend on one model family.
- **Pando has a fidelity ceiling.** It may learn that a convention exists without knowing whether a particular moment is apt. Warnings, owner judgment, and selective abstention remain necessary.


# Part III — System Vocabulary

## 10. Botanical and Compiler Naming

### 10.1 Botanical concepts

| Name | System role |
|---|---|
| **Pando** | the whole system: one owner, many context-specific realizations |
| **Heartwood** | global and partially pooled manner factors |
| **Sapwood** | expressive style markers, usage evidence, and current activation |
| **Cambium** | owner-approved semantic plan and relational obligations |
| **Abscission** | decay, dormancy, and retirement of behavioral activation; never changes authorization |
| **Tropism** | the owner’s characteristic accommodation to the current interaction |
| **Phenology** | temporal estimation, rolling-origin replay, and lifecycle calibration |
| **Etiolation** | low-confidence or dormant state that reduces automatic use and seeks fresher evidence |
| **Sport** | a relationship- or interaction-specific manner component that demonstrably improves on parent factors |

### 10.2 Compiler concepts

| Name | System role |
|---|---|
| **IntentIR** | owner-approved propositions, speech act, purpose, modality, uncertainties, and relational obligations |
| **AudienceIR** | rhetorical target, venue, native exposure, field-level provenance, and unresolved conditions |
| **PolicyIR** | deterministic per-subject authorization decisions, applicable exceptions, warnings, and immutable policy snapshot |
| **MannerIR** | resolved register coordinates, supported interactions, uncertainty, dial path, and prohibited carryover |
| **DraftIR** | candidate text plus span-to-proposition mapping, manner provenance, and detected subjects |
| **Draft certificate** | local record that binds a presented draft to its input digests, evidence, policy, and verifier reports |
| **Reference monitor** | the small trusted component that evaluates grants, validates overrides, enforces compartments, and denies communication actions |
| **Identity compartment** | owner-defined evidence-flow boundary across accounts, venues, corpora, capsules, retrieval, adaptation, and feedback |
| **Compartment bridge** | explicit reviewed authorization for a defined evidence flow between compartments |
| **Register anchor** | reviewed manner state associated with a context |
| **Register path** | constrained interpolation between compatible anchors; the implementation of a local language dial |
| **Evidence budget** | hard bound on the amount, age, sensitivity, and scope of personalization evidence usable for an event |
| **Proof-carrying draft** | owner-visible draft accompanied by a reconstructable local certificate; not a claim of formal semantic proof |


# Part IV — Audience and Authorization Model

## 11. Audience Exposure Envelope

The canonical event-level representation is `AudienceIR`, whose principal payload is `audience_state`. It records exact principals where known, predicates or reviewed classes where enumeration is impossible, and field-level provenance where the platform cannot supply a definitive answer.

```yaml
audience_state:
  audience_state_id: string
  observed_at: timestamp

  rhetorical:
    addressed: [principal_id]
    primary_style_target:
      kind: principal | principal_set | venue | follower_base | public
      id: string | null

  venue:
    venue_context_id: string
    profile_version: string
    profile_fingerprint: string

  native_exposure:
    current_viewers:
      kind:
        exact_principals
        | principal_set
        | access_predicate
        | venue_population
        | unbounded_public
        | unresolved
      principals: [principal_id]          # exact_principals only
      principal_set_id: string | null     # principal_set only
      predicate_ref: string | null        # access_predicate only
      venue_context_id: string | null     # venue_population only

    future_history_viewers:
      value: none | future_venue_members | public | unresolved

    unidentified_viewers:
      value: none | possible | expected | unbounded | unresolved

    discoverability:
      value: hidden | invite_only | platform_searchable | web_searchable | unresolved

    native_redistribution:
      capabilities:
        - forwardable
        - shareable
        - quote_repostable
        - embeddable
      unresolved: bool

    permanence:
      value: ephemeral | durable | searchable | externally_archivable | unresolved

    automated_observers:
      kind: none | known | possible_unidentified | unbounded | unresolved
      principals: [principal_id]

  secondary_propagation:
    screenshot_or_copy_risk: low | possible | high | unknown

  field_provenance:
    current_viewers: field_observation
    future_history_viewers: field_observation
    unidentified_viewers: field_observation
    discoverability: field_observation
    native_redistribution: field_observation
    permanence: field_observation
    automated_observers: field_observation

  unresolved_conditions: [string]
  canonical_digest: string
```

Each `field_observation` records:

```yaml
field_observation:
  source: live_read_only_adapter | manual_owner | cached_profile | platform_documentation | unavailable
  observed_at: timestamp
  confidence: exact | strong | inferred | unresolved
  source_version: string | null
```

`current_viewers` is a discriminated union. A valid instance contains only the fields appropriate to its `kind`; invalid combinations are rejected by schema validation.

The schema separates two ideas that v4 partially conflated:

- **actual unenumerated exposure**, such as an open public feed or unidentified current viewers;
- **epistemic uncertainty**, such as not knowing whether future members can read history.

Actual unenumerated exposure is part of the exposure value. Epistemic uncertainty belongs in the field value and provenance and is handled by three-valued reasoning.

## 12. Platform Profiles and Live Context Capture

A platform profile defines how native metadata maps into `AudienceIR` and how each exposure dimension is compared. It describes exposure; it does not decide permission.

Examples:

| Context | Rhetorical/style target | Native exposure model | Typical grant basis |
|---|---|---|---|
| One-to-one DM | the other person | exact native accounts; copying possible | principal grant |
| Small fixed group | group or one addressed member | exact members plus history rules | principal-set or venue grant |
| Large private Discord channel | channel regulars and addressed users | role- or venue-bounded, mutable, possibly future readers | venue-context grant |
| Open Discord server | server/channel community | open membership with unidentified present and future viewers | venue or broad exposure grant |
| Public reply | addressed account plus imagined thread audience | unbounded, searchable, quotable, repostable | open-web exposure grant |
| Protected/followers-only feed | follower base or imagined subset | mutable access predicate, not exact principals | follower-context exposure grant |
| Public standalone post | public or follower base | unbounded and durable | open-web exposure grant |

A public reply may be stylistically aimed at one person while being policy-evaluated as open web.

```yaml
platform_profile:
  platform_profile_id: string
  platform: string
  profile_version: string
  profile_fingerprint: string
  adapter_version: string | null

  supported_fields:
    - current_viewers
    - future_history_viewers
    - unidentified_viewers
    - discoverability
    - native_redistribution
    - permanence
    - automated_observers

  comparison_rules_version: string
  field_mapping_version: string
  assumptions: [string]
  documented_or_observed_at: timestamp
```

The profile version identifies behavior; the fingerprint binds the exact comparison rules, mappings, and assumptions. Updating documentation without changing semantics need not invalidate grants, but any change to a relevant bound field or comparison rule creates a new fingerprint.

### 12.1 V1 manual context capture

The first implementation MUST support a manual mode in which the owner selects or confirms:

- owner identity and identity compartment;
- platform and venue;
- rhetorical target;
- current viewer form;
- discoverability, future-history, redistribution, and permanence;
- any unresolved condition.

Defaults may be remembered, but every material change is visible.

### 12.2 Read-only adapter

A later adapter MAY read stable account, conversation, channel, role, and exposure metadata. It receives no send, post, react, forward, scheduling, or account-management scope.

The networked adapter is a narrow boundary process: it cannot read the Pando corpus, indexes, capsules, policy registry, or model prompts. By default it emits typed metadata only. Live message content enters through manual paste or a separately reviewed future mode.

```yaml
context_capture:
  mode: manual | read_only_adapter
  adapter_id: string | null
  adapter_version: string | null
  observed_at: timestamp
  stale_fields: [string]
  owner_confirmed_fields: [string]
```

Stale or unavailable metadata falls back to explicit owner confirmation or `unresolved`; it is never silently replaced with an old permissive value.

## 13. Authorization Grant Types

### 13.1 Principal-set grant

Authorizes a policy subject only when the event’s native viewer population is provably covered by one immutable principal set and all additional exposure constraints are satisfied.

Use for:

- dyadic nicknames;
- small private-group jokes;
- person-bound relationship references;
- disclosures intended only for named people.

Separate grants are never unioned to manufacture a wider permission.

### 13.2 Venue-context grant

Authorizes a policy subject in a human-recognized social venue under a reviewed access profile, despite ordinary membership churn.

Use for:

- channel vocabulary;
- server emotes;
- mailing-list or forum conventions;
- recurring venue-specific interaction styles.

The grant is bound to a reviewed venue-profile fingerprint. Ordinary changes that remain within the reviewed profile do not invalidate it; a material exposure change moves it to `needs_review`.

### 13.3 Exposure-class grant

Authorizes a policy subject whenever the event is provably no wider than a reviewed exposure predicate such as:

- fixed private group;
- mutable bounded venue;
- followers-only mutable audience;
- organization-wide;
- platform-searchable public;
- open web, searchable, durable, and reshareable.

### 13.4 Statistical communities are not authorization principals

Pando distinguishes:

```yaml
latent_community_id   # statistical pooling and manner estimation only
venue_context_id      # reviewed social/platform context
principal_set_id      # immutable named principals
exposure_class_id     # reviewed abstract exposure predicate
```

A clustering algorithm may suggest a manner factor. It may not create or widen a grant.

```yaml
principal_set:
  principal_set_id: string
  owner_label: string
  member_principal_ids: [string]
  membership_digest: string
  immutable: true
  created_at: timestamp
  status: active | retired

exposure_class:
  exposure_class_id: string
  owner_label: string
  predicate_version: string
  exposure_predicate:
    current_viewer_rule:
      kind: custom_predicate | unbounded_public
      predicate_ref: string | null
    future_history_max: none | future_venue_members | public
    unidentified_viewers_max: none | possible | expected | unbounded
    discoverability_max: hidden | invite_only | platform_searchable | web_searchable
    redistribution_capabilities_max:
      - forwardable
      - shareable
      - quote_repostable
      - embeddable
    permanence_max: ephemeral | durable | searchable | externally_archivable
    automated_observers_max: none | known | possible_unidentified | unbounded
  canonical_digest: string
  owner_reviewed_at: timestamp
  status: active | retired
```

Changing principal-set membership creates a new set ID. Changing an exposure predicate creates a new version and digest.

### 13.5 Exceptions and deny rules

Positive grants MAY contain explicit exceptions, and standing policy MAY contain deny rules. This supports “public-safe generally, but not in this employer venue” without forcing the owner to retire a broad grant.

Deterministic precedence is:

```text
non-overridable technical invariant
> valid event-specific prohibition
> matching deny or exception
> matching positive grant
> subject default
```

Statistical evidence never participates in this precedence chain.

```yaml
policy_rule:
  policy_rule_id: string
  effect: deny | warn
  subject_refs: [policy_subject_ref] | ANY
  predicate_ref: string
  owner_identity_ids: [string] | ANY
  identity_compartment_ids: [string] | ANY
  status: active | retired
  created_at: timestamp
  owner_note: string | null
```

## 14. Grant and Policy Schema

A grant constrains the complete relevant exposure envelope rather than reducing it to a visibility and permanence scalar.

```yaml
authorization_grant:
  grant_id: string

  subject_ref:
    kind: style_marker | semantic_asset
    id: string
    sense_scope:
      kind: exact_sense | all_senses
      sense_id: string | null

  basis:
    kind: principal_set | venue_context | exposure_class
    id: string
    current_viewer_rule:
      kind: covered_by_basis | custom_predicate | unbounded_public
      predicate_ref: string | null

  exposure_constraints:
    future_history_max: none | future_venue_members | public
    unidentified_viewers_max: none | possible | expected | unbounded
    discoverability_max: hidden | invite_only | platform_searchable | web_searchable
    redistribution_capabilities_max:
      - forwardable
      - shareable
      - quote_repostable
      - embeddable
    permanence_max: ephemeral | durable | searchable | externally_archivable
    automated_observers_max: none | known | possible_unidentified | unbounded
    uncertainty_policy: fail_closed | require_review

  contextual_constraints:
    owner_identity_ids: [string] | ANY
    identity_compartment_ids: [string] | ANY
    platform_ids: [string] | ANY
    venue_ids: [string] | ANY
    speech_acts: [string] | ANY
    purposes: [string] | ANY

  exceptions: [policy_predicate_ref]
  reviewed_profile_fingerprint: string | null

  status: active | needs_review | retired
  valid_from: timestamp
  valid_until: timestamp | null
  created_at: timestamp
  owner_note: string | null
```

`covered_by_basis` means that the event’s current viewer scope must be provably contained by the principal set, venue population under the reviewed profile, or exposure-class predicate named by `basis`. A `custom_predicate` is separately versioned and content-addressed. `redistribution_capabilities_max` is interpreted by set containment: the event’s native capabilities must be a subset of the grant’s reviewed maximum.

A venue grant MUST carry `reviewed_profile_fingerprint`. A principal-set or exposure-class grant MAY carry a profile fingerprint when it depends on platform-specific semantics.

A single grant must independently cover the event. Pando does not combine narrower grants unless the owner creates a new explicit grant representing the union.

## 15. Dynamic Membership and Material Venue Change

A mutable venue is not equivalent to an immutable group.

- A venue-context grant survives ordinary membership churn when the owner’s policy is “this is appropriate in this place.”
- A principal-set grant does not silently expand when a venue adds members.
- A material profile change marks dependent grants `needs_review`.
- A grant in `needs_review` does not automatically cover identity-bound or sensitive material.

Material changes include:

- private becoming public;
- role restrictions being removed;
- future members gaining access to old history;
- discoverability becoming broader;
- public invite links being enabled;
- redistribution capabilities being added;
- bots, bridges, or integrations exporting content;
- a durable archive becoming public;
- a major change in venue purpose;
- a platform semantics change that invalidates the adapter’s comparison rules.

The profile updater records a human-readable diff and the fingerprints before and after the change.

### 15.1 Historical exposure is reconstructed conservatively

Exports rarely contain membership history, past access rules, or material-change dates. Historical exposure reconstruction is best-effort by design.

V1 rules for historical events:

- historical exposure metadata is coarse, versioned, and field-specific;
- reuse and regurgitation checks treat unresolved content as potentially private;
- intimacy-evidence claims treat unresolved venues as potentially broad;
- uncertainty degrades style-evidence weighting, never creates authorization;
- generation-time exposure is compiled from current manual or read-only context, not inherited from historical reconstruction.

This keeps historical uncertainty where it is survivable: it may reduce evidence utility or increase warnings, but it cannot widen disclosure.

## 16. Exposure Partial Order and Coverage

Exposure is a product partial order over dimensions for which the platform profile defines a comparison.

For two fully resolved exposure states `A1` and `A2`:

```text
A1 ⪯ A2
iff
for every relevant comparable dimension d:
    A1[d] ≤d A2[d]

A1 ≺ A2
iff
A1 ⪯ A2
and for at least one dimension d:
    A1[d] <d A2[d]
```

`⪯` is the non-strict “no wider than” relation; `≺` means strictly narrower on at least one dimension. If one dimension widens and another narrows, the states may be incomparable. A large ephemeral invite-only room and a small web-searchable durable forum are not forced onto one ladder.

Epistemic uncertainty is not the top element of the exposure order. A directional comparison such as `compare_exposure(candidate, reference)` returns:

```text
EQUAL
WIDER
NARROWER
INCOMPARABLE
UNKNOWN
```

Grant evaluation is separate:

```text
covers(grant, event) -> COVERED | NOT_COVERED | UNKNOWN
```

`COVERED` requires a proof from resolved values, or a grant broad enough that all possible unresolved values remain within its predicate. `UNKNOWN` fails closed for identity-bound or sensitive subjects and may produce `WARN_REVIEW` for lower-risk manner.

The monotonicity invariant is:

```text
known(A1 ⪯ A2)  =>  Eligible(A2) ⊆ Eligible(A1)
```

Required transition tests include:

- fixed principal set → mutable venue population;
- role-bounded → open membership;
- private → platform-searchable;
- current members only → future members can read history;
- no native redistribution → forwarding or quote-reposting;
- bounded venue → unbounded public;
- durable → searchable;
- protected feed → public feed;
- resolved metadata → unresolved metadata;
- profile fingerprint change with a dependent venue grant.

## 17. Unknown and Unidentified Viewers

Unknown or unidentified viewers do not disable personalization wholesale.

They disable subjects whose authorization requires identifying or bounding every viewer. Pando may still use:

- public-safe Heartwood manner;
- platform-appropriate register;
- venue-authorized vocabulary;
- open-web-approved catchphrases;
- generic relational obligations appropriate to the speech act.

When an unresolved field is irrelevant to a grant because the grant already covers the widest possible value on that dimension, the compiler may still return `COVERED`. It records the unresolved condition in the certificate.


# Part V — Policy Subjects, Intent, and Owner Override

## 18. Style Markers, Semantic Assets, and Policy Subjects

V4 placed lexical behavior, private facts, quotations, and commitments in one `protected_item` schema. V5 preserves one policy interface but separates the underlying types.

### 18.1 Style marker

A style marker is an expressive form whose naturalness, comprehension, and authorization may vary by sense, audience, venue, and time.

```yaml
style_marker:
  marker_id: string
  kind:
    lexical
    | construction
    | emoji
    | custom_emote
    | reaction
    | paralanguage

  forms: [string]
  senses:
    - sense_id: string
      description: string

  sensitivity: ordinary | socially_sensitive | confidential
  default_action: allow | warn | require_override

  behavior_by_scope:
    - sense_id: string
      scope:
        kind: principal | principal_set | venue | exposure_class | compartment | global
        id: string
      owner_usage: decayed_float
      interlocutor_usage: decayed_float | null
      activation: float
      comprehension_estimate: float | null
      freshness: float
      evidence_confidence: float
      dispersion: float
      first_seen: timestamp
      last_seen: timestamp
      lifecycle: candidate | active | dormant | retired
      half_life: duration | null

  provenance: [event_ref]
```

Behavioral fields are meaningful only for style markers and are always sense- and scope-specific.

### 18.2 Semantic asset

A semantic asset is substantive content whose use may be limited by audience, purpose, owner identity, or context.

```yaml
semantic_asset:
  asset_id: string
  kind:
    entity
    | private_fact
    | relationship_reference
    | shared_event
    | quotation
    | commitment
    | indirect_reference
    | recommendation_basis

  canonical_description: string
  aliases: [string]
  sensitivity: ordinary | socially_sensitive | confidential
  default_action: allow | warn | require_override

  temporal_validity:
    valid_from: timestamp | null
    valid_until: timestamp | null
    status: current | stale | disputed | superseded | unknown

  provenance: [event_ref]
  owner_note: string | null
```

A commitment does not have `their_usage`; a private fact does not become “dormant” merely because it has not been mentioned recently. Separating the types prevents those category mistakes.

`Sensitivity` does not create or widen authorization. It selects conservative defaults for unresolved coverage, warning prominence, evidence-budget eligibility, and regurgitation thresholds.

### 18.3 Policy-subject reference

Authorization, intent, verification, and override schemas refer to either type through one tagged reference:

```yaml
policy_subject_ref:
  kind: style_marker | semantic_asset
  id: string
  sense_id: string | null   # permitted only for style_marker
```

The phrase **protected subject** refers to any policy subject whose default or applicable rule is not unconditional `allow`.

A surface form may map to both a style marker and a semantic asset. For example, a nickname may be manner-like in one sense while presupposing a private relationship in another. In that case both policies apply, and any substantive relational meaning must already be present in an approved proposition. A standing marker grant cannot bypass INV-11.

## 19. V1 Detection Boundary

V1 SHOULD implement:

- manual style-marker and semantic-asset registration;
- exact matching;
- Unicode, case, punctuation, and common-inflection normalization;
- phrase-boundary handling;
- simple entity and alias matching;
- quotation and long-overlap detection;
- an optional best-effort semantic detector for paraphrases and described private facts;
- warnings for uncertain semantic matches;
- provenance reporting for every match.

V1 is not required to discover every sensitive fact, implication, presupposition, or paraphrase automatically. It MUST avoid claiming comprehensive semantic non-disclosure.

A statistical detector proposes a match and confidence. It does not decide authorization.

## 20. Policy Compilation

The deterministic policy compiler returns per-subject decisions and then derives one aggregate event decision.

```yaml
policy_subject_decision:
  subject_ref: policy_subject_ref
  result: COVERED | NOT_COVERED | UNKNOWN
  action: allow | warn_review | require_override
  matched_grant_id: string | null
  matched_exception_id: string | null
  reason_code: string
  unresolved_conditions: [string]

policy_result:
  policy_snapshot_id: string
  audience_state_digest: string
  intent_contract_digest: string
  identity_compartment_id: string

  subject_decisions: [policy_subject_decision]
  event_prohibitions: [string]
  unresolved_conditions: [string]

  aggregate_decision:
    ALLOW | WARN_REVIEW | REQUIRE_OVERRIDE | BLOCK_TECHNICAL
```

- **ALLOW:** automatic generation may proceed.
- **WARN_REVIEW:** generation may proceed, but the owner sees a specific caution.
- **REQUIRE_OVERRIDE:** requested content is outside standing automatic authorization or an owner-declared high-risk category applies.
- **BLOCK_TECHNICAL:** generation cannot coherently proceed because a required input, identity boundary, or compiler check is unresolved. The owner may change the event state or proceed outside Pando; this is not a moral judgment.

The policy snapshot is immutable and content-addressed:

```yaml
policy_snapshot:
  policy_snapshot_id: string
  active_grant_ids: [string]
  active_policy_rule_ids: [string]
  venue_profile_fingerprints: [string]
  compartment_bridge_ids: [string]
  compiler_version: string
  canonical_digest: string
  created_at: timestamp
```

Statistical components cannot edit it.

## 21. Owner Override and Policy Change

A one-time event override and a persistent policy change are different types with different consequences.

### 21.1 One-time event override

```yaml
event_override:
  override_id: string
  generation_event_id: string
  subject_ref: policy_subject_ref

  intent_contract_digest: string
  audience_state_digest: string
  venue_profile_fingerprint: string
  policy_snapshot_id: string
  owner_identity_id: string
  identity_compartment_id: string

  decision: allow_once
  created_at: timestamp
  expires_at: timestamp | null
```

Any change to the following invalidates the override:

- required, optional, forbidden, or uncertain propositions;
- speech act or purpose;
- owner identity or identity compartment;
- recipients or rhetorical target;
- platform, venue, or venue-profile fingerprint;
- any exposure field;
- subject or sense;
- policy snapshot;
- generation event.

Canonical serialization rules for every digest are versioned and tested. A hash without defined serialization and field coverage is not considered binding.

### 21.2 Persistent policy change

```yaml
policy_change:
  change_id: string
  prior_policy_snapshot_id: string
  resulting_grant_or_rule_id: string
  reviewed_diff: object
  created_at: timestamp
  owner_note: string | null
```

The UI previews examples of contexts newly covered or excluded. A persistent change is never inferred from repeated one-time overrides.

### 21.3 Requested conflict UI

When the owner explicitly requests protected content:

```text
This requested subject is not automatically approved for the current exposure.

[Remove it from the intent]
[Allow once for this exact event]
[Change the standing policy]
```

### 21.4 Unexpected generated material

When a model introduces a protected subject that the owner did not request, the default path is:

```text
This candidate introduced protected material that is not in the approved intent.

[Reject and regenerate]
[Inspect how it entered the candidate]
[Allow once after an additional confirmation]
```

Unexpected model output is treated as a possible semantic, retrieval, or regurgitation failure. It is never silently converted into a standing grant.

## 22. Intent Contract and Proposition Provenance

The intent contract is the canonical source of substantive meaning.

```yaml
intent_contract:
  intent_contract_id: string
  version: integer
  owner_identity_id: string
  identity_compartment_id: string

  purpose: string
  speech_act: string

  propositions:
    - proposition_id: string
      neutral_realization: string
      requiredness: required | optional
      polarity: assert | deny | ask | request
      modality: certain | tentative | conditional
      source:
        kind: owner_intent | owner_confirmed_thread | semantic_asset
        refs: [string]
      source_confidence: float
      permitted_disclosures: [policy_subject_ref]
      prohibited_inferences: [string]

  forbidden_propositions:
    - proposition_id: string
      description: string

  relational_obligations:
    warmth: required | optional | neutral
    acknowledgment: required | optional | neutral
    apology: required | optional | neutral
    gratitude: required | optional | neutral
    boundary_clarity: required | optional | neutral
    directness: low | medium | high | unspecified

  explicit_policy_subjects: [policy_subject_ref]
  factual_uncertainties: [string]
  owner_constraints: [string]

  approved_at: timestamp
  canonical_digest: string
```

`purpose` and `speech_act` are canonical, versioned vocabulary IDs even when the owner-facing UI presents natural-language labels. This makes grant constraints and evaluation comparisons deterministic.

After an override, policy update, or owner-approved removal, the resulting contract becomes the **policy-approved intent contract** against which semantic fidelity is evaluated.

If a required proposition contains an unauthorized subject, Pando pauses before drafting. It does not create a superficially compliant draft by omitting the proposition.

## 23. High-Risk Categories and Restricted Realization

The following categories are outside normal v1 use and trigger `REQUIRE_OVERRIDE`:

- messages the owner marks as directed to a minor;
- crisis intervention or imminent safety communication;
- substantive medical, legal, or financial advice;
- employer-governed or organizational communication where personal processing is questionable;
- intimate-partner drafting where the owner has marked the relationship;
- coercive communication or concealed automation.

Non-owner impersonation is not an override category. It is technically unsupported under INV-03.

Category triggers come in two kinds:

- **Intent-content categories** may be flagged from the owner’s own intent text. Classifying the owner’s request is not participant profiling.
- **Audience-attribute categories** fire only on owner declaration per event or through a generic `require_override_mark` on a principal, relationship context, or venue. Pando does not infer age, employment, or relationship status.

### 23.1 `realize_only` mode

After a high-risk override, Pando defaults to restricted realization:

```yaml
generation_mode:
  kind: realize_only

  owner_supplied_propositions_required: true
  history_may_add_facts: false
  model_may_add_recommendations: false
  model_may_add_commitments: false
  factual_uncertainties_must_surface: true
  raw_history_retrieval: prohibited
```

This mode allows the owner to turn an explicit proposition set into audience-appropriate wording. It does not authorize Pando to determine substantive advice or fill missing facts from history. V1 does not offer a second override that turns a flagged high-risk event back into unconstrained normal generation; the owner may draft outside Pando.


# Part VI — Minimum Viable Personal-Use Guardrails

## 24. V1 Data and Trust Posture

The v1 posture is:

> Pando may ingest selected personal communication sources and retain them broadly on owner-controlled hardware, within owner-defined identity compartments. Received text may provide context but never becomes owner voice. Private-history processing is local. The trusted computing base is kept small enough to inspect: schemas, canonicalization, exposure comparison, grant evaluation, override validation, compartment enforcement, proposition provenance, certificate binding, and action denial.

“Local” is a deployment fact, not a sufficient security argument. Before private ingest, the project records a lightweight threat model covering:

1. which data is private or compartment-sensitive;
2. which processes may read each data class;
3. which processes have network access;
4. where logs, caches, indexes, temporary files, and backups reside;
5. which components are trusted to enforce policy;
6. how untrusted messages, archives, models, and dependencies are contained;
7. which actions are technically unavailable;
8. what remains outside the model, including OS compromise and recipient behavior.

Consent-state metadata and formal contact-by-contact administration are not modeled in v1. Retention and deletion remain owner-managed unless the use basis changes.

## 25. Guardrails Required in V1

1. **No communication capability.** The model and UI cannot send, post, react, forward, or schedule.
2. **Private-history locality.** Natural-history text, embeddings, indexes, adapters, and content-rich traces remain on owner-controlled hardware.
3. **Synthetic-only rented compute.** Rented compute receives only synthetic data and owner-authored paired probes created for the project.
4. **Explicit data root.** All Pando-managed source copies, normalized data, indexes, models, logs, and temporary files live under documented roots outside cloud-synchronized directories unless the owner explicitly approves otherwise.
5. **Restrictive filesystem access.** Pando data directories use ordinary OS permissions appropriate to one owner.
6. **Network minimization.** Private-data import, indexing, retrieval, and local generation processes are denied network egress where practical. Any component requiring network access is separated from private content.
7. **Loopback-only local UI.** A web UI binds to loopback only and uses origin/CSRF protection plus an unguessable session token.
8. **No content-rich telemetry.** Remote crash reporting, analytics, prompt logging, and content-rich debug logs are disabled by default.
9. **Controlled dependencies.** The project uses a lockfile, pinned parser/model dependencies where practical, and a recorded model provenance.
10. **Parser limits.** Archive parsers do not execute embedded content and impose size, nesting, decompression, and resource limits.
11. **Protected temporary storage.** Temporary files remain under the documented protected root and are removed on normal completion.
12. **Backup review.** The owner explicitly reviews whether backups or snapshot tools include each Pando data root.
13. **Clipboard awareness.** Copying a private draft warns when OS cloud clipboard synchronization is enabled or unknown. Clipboard use is not treated as a secure boundary.
14. **Read-only platform permissions.** Any live adapter has no write or communication scope.
15. **Data-location diagnostic.** One command lists every known Pando source, cache, model, index, log, temporary, and backup location.
16. **Early exclusion.** Owner-declared source exclusions are applied from native metadata before content normalization where possible, with a normalized-ID backstop before persistence or modeling.
17. **Private-history generation gate.** Typed policy, compartment, proposition-provenance, and candidate verification paths exist before private history influences a draft.
18. **Final holdout reservation.** The lockbox split is assigned before exploratory modeling.

The owner SHOULD use ordinary device and backup encryption. Pando does not build its own enterprise key-management system.

## 26. Deferred Hardening Backlog

The following are not v1 gates:

- contact consent-state tracking and opt-out administration;
- formal source-to-derivative deletion lineage;
- cryptographic erasure workflows;
- backup tombstones and restoration audits;
- fixed retention schedules;
- learned-representation deletion guarantees;
- formal supply-chain attestation;
- enterprise parser sandboxing;
- formal incident-response administration;
- multi-user access control;
- remote service isolation;
- commercial policy and legal-compliance workflows.

They become relevant if Pando’s use basis, threat model, or deployment changes. Deferral does not permit the project to describe v1 as providing those guarantees.


# Part VII — Data Model, Identity Compartments, and Ingest

## 27. Principals, Owner Identities, and Compartments

### 27.1 Principal model

```yaml
principal:
  principal_id: string
  kind: person | organization | role_account | bot | unknown

  aliases:
    - platform: string
      native_id: string
      display_name: string
      handle: string | null
      valid_from: timestamp | null
      valid_to: timestamp | null

  resolution_confidence: float
  require_override_mark: bool
  owner_note: string | null
```

V1 rules:

- platform-native stable identifiers are the resolution anchor;
- display names, nicknames, and mutable handles are informative only;
- a new native ID with a familiar display name remains a new principal until owner-merged;
- ambiguous identities fail closed only where the relevant grant requires resolved identity;
- a manual merge or split marks affected principal-bound grants `needs_review`; it never widens them automatically;
- a role account is not assumed to represent the same human across time.

### 27.2 Owner identity

An owner identity is an account or pseudonym under which Pando may legitimately realize the owner’s voice.

```yaml
owner_identity:
  owner_identity_id: string
  owner_label: string
  principal_aliases: [principal_alias_ref]
  identity_compartment_id: string
  pseudonymous: bool
  active: bool
```

A third-party principal cannot be converted into an owner identity merely by selecting it at generation time.

### 27.3 Relationship context

A relationship context is the owner-identity-specific link used for manner estimation and owner-declared generation defaults. It is not an inferred personality or vulnerability profile.

```yaml
relationship_context:
  relationship_context_id: string
  owner_identity_id: string
  identity_compartment_id: string

  counterpart:
    kind: principal | principal_set
    id: string

  owner_label: string
  require_override_mark: bool
  owner_note: string | null
  status: active | retired
```

A model may estimate a manner effect for a relationship context. It may not infer labels such as intimate partner, minor, employer, or vulnerable person. Those meanings enter only through owner declarations or generic marks.

### 27.4 Identity compartment

```yaml
identity_compartment:
  compartment_id: string
  owner_label: string
  owner_identity_ids: [string]
  permitted_venue_ids: [string] | ANY

  evidence_policy:
    corpus_sources: [source_ref]
    cross_compartment_corpus_induction: prohibited | reviewed
    cross_compartment_retrieval: prohibited | reviewed
    cross_compartment_capsule_inheritance: prohibited | reviewed
    cross_compartment_adapter_use: prohibited | reviewed
    cross_compartment_feedback_promotion: prohibited | reviewed
    protected_subject_discovery_scope: compartment_only | reviewed_shared

  voice_objective:
    mode: preserve | attenuate_linkability
    against_compartment_ids: [string]
    owner_decision_ref: string | null
    declared_voice_cost_budget: object | null

  reviewed_at: timestamp
  status: active | retired
```

The default is no cross-compartment influence. A compartment may contain several owner accounts that are intentionally one identity; separate compartments may belong to the same human while remaining computationally isolated.

### 27.5 Compartment bridge

```yaml
compartment_bridge:
  bridge_id: string
  source_compartment_id: string
  target_compartment_id: string

  permitted_flows:
    - corpus_induction
    - capsule_summary
    - selected_style_dimensions
    - curated_examples
    - retrieval
    - adapter_state
    - protected_subject_discovery
    - linkability_evaluation
    - feedback_promotion

  subject_scope: [policy_subject_ref] | ANY
  venue_scope: [venue_context_id] | ANY
  valid_until: timestamp | null
  owner_decision_ref: string
  status: active | retired
```

A bridge is directional and flow-specific. “Capsule summary may cross” does not imply raw retrieval or adapter sharing.

Anti-linkability is not enabled merely by placing identities in separate compartments. Compartment isolation prevents evidence leakage; anti-linkability additionally changes the output objective and therefore requires a separate dated owner decision under INV-00.

## 28. Venue Registry

The venue enum is shared with `AudienceIR`.

```yaml
venue_context:
  venue_context_id: string
  platform: string
  native_server_or_space_id: string | null
  native_channel_or_thread_id: string | null
  owner_label: string

  kind:
    dm
    | group_dm
    | server_channel
    | organization_channel
    | private_feed
    | public_feed
    | public_thread
    | other

  membership_mode:
    fixed
    | mutable_bounded
    | role_bounded
    | open_membership
    | unbounded

  history_access: current_members_only | future_members | public | unresolved
  discoverability: hidden | invite_only | platform_searchable | web_searchable | unresolved
  redistribution_capabilities:
    - forwardable
    - shareable
    - quote_repostable
    - embeddable
  permanence: ephemeral | durable | searchable | externally_archivable | unresolved

  require_override_mark: bool
  profile_version: string
  profile_fingerprint: string
  last_observed_at: timestamp
```

Platform adapters create or update profiles. The owner may correct incomplete metadata. A material change creates a versioned diff and invalidates dependent venue grants as specified in §15.

At compilation, `history_access: current_members_only` maps to `future_history_viewers: none`; `future_members` maps to `future_venue_members`; `public` maps to `public`; and `unresolved` remains unresolved with field provenance. The mapping is versioned in the platform profile.

## 29. Normalized Event Schema

```yaml
event:
  event_id: string                 # canonical UUID or namespaced stable ID
  source_namespace: string
  native_message_id: string | null
  native_thread_id: string | null
  import_run_id: string
  source_version: string
  content_hash: string
  import_ts: timestamp

  ts: timestamp
  thread_episode_id: string
  sender_principal_id: string
  author_kind: owner | contact | bot | system

  owner_identity_id: string | null
  identity_compartment_id: string | null

  reply_to_event_id: string | null
  quoted_spans: [span]
  text: string
  language: string | null
  code_switch_spans: [span]

  mentions: [principal_id]
  emote_ids: [string]
  reactions:
    - actor_principal_id: string
      target_event_id: string
      reaction: string
      ts: timestamp

  attachments:
    - kind: string
      retained_metadata: object

  edits:
    - ts: timestamp
      prior_hash: string
      prior_text_retained: bool
  deleted: bool
  retracted: bool

  participants_snapshot: [principal_id]
  venue_context_id: string
  venue_profile_fingerprint: string
  audience_state_ref: string

  addressee:
    resolved: [principal_id]
    confidence: float
    basis: native_reply | mention | thread_structure | inferred | unknown

  origin:
    kind: organic | pasted | model_drafted | mixed | unknown
    provenance_confidence: float
    known_assistance_source: string | null

  holdout_partition:
    development
    | calibration
    | final_historical_holdout
    | prospective_stream
```

All IDs are namespaced or canonical; a bare platform message number is never assumed globally unique.

Attachment metadata uses an allowlist. Filenames, paths, geolocation, and other sensitive fields are not retained merely because an exporter provides them.

Deleted or retracted text is excluded from owner-voice exemplars by default. A project configuration states whether edit history retains prior text locally or only hashes and final text.

## 30. Import Pipeline

The v1 pipeline is:

```text
source-native metadata scan
  → owner exclusion prefilter
  → archive validation and bounded parsing
  → normalization and canonical IDs
  → normalized-ID exclusion backstop
  → principal, owner-identity, compartment, and venue resolution
  → owner/contact/quoted-span classification
  → exact and near-duplicate clustering
  → thread/episode construction
  → contamination and origin annotation
  → fixed partition assignment
  → event-store commit
  → manner and policy-subject analysis
```

Minimum importer rules:

- use native stable IDs where available;
- reject or quarantine malformed or resource-exhausting archives;
- avoid importing attachment bodies by default;
- treat quoted or forwarded material as non-owner text;
- preserve reply references, timestamps, edits, deletions, mentions, reactions, and venue data where available;
- do not assign relationship, policy, or identity-compartment meaning inside a source parser;
- apply owner exclusions before text normalization where native metadata permits;
- apply a normalized-ID backstop before persistence or modeling;
- keep unresolved group streams available for weak venue statistics without pretending to know every addressee.

The exclusion primitive is generic and owner-declared:

```yaml
owner_exclusion_rule:
  exclusion_rule_id: string
  source_namespace: string
  target:
    kind: principal | conversation | thread | venue | native_predicate
    native_ids: [string]
    predicate: string | null
  owner_reason: string | null
  created_at: timestamp
  status: active | retired
```

`owner_reason` has no system semantics. Pando does not infer participant categories to create exclusions.

Dropping a conversation from Pando does not delete it from the original export, source platform, or unrelated backup. The data-location diagnostic makes that boundary visible.

## 31. Holdout Reservation and Leakage Control

After the first successful normalization and before exploratory manner or marker analysis:

1. cluster exact and near duplicates;
2. construct complete threads or bounded interaction episodes;
3. choose a fixed chronological cutoff and guard band;
4. assign a whole thread or episode to one partition;
5. reserve a calibration partition distinct from the final lockbox;
6. place the designated recent interval into `final_historical_holdout`;
7. route future live data to `prospective_stream`;
8. freeze partition assignments by import and content digest.

No retrieval condition may use:

- the same thread or episode as the test event;
- an earlier or later duplicate of the target;
- events beyond the event-time boundary;
- final-holdout content during development;
- post-Pando feedback unless the condition explicitly tests that stream.

The final historical holdout is a one-shot lockbox for a designated model family and decision. After it is opened, tuning against its results makes it development evidence; a new confirmatory claim requires new prospective or separately locked data.

## 32. Data Taxonomy, Contamination, and Provenance

### 32.1 Modeling taxonomy

- **Owner-authored addressed messages:** support audience-conditioned manner within their compartment.
- **Two-sided turn pairs with reliable structure:** additionally support Tropism and accommodation.
- **Owner-authored messages in unresolved groups:** support platform and venue factors; relationship attribution remains weak.
- **Received messages:** current-thread interpretation, comprehension evidence, and stimulus only.
- **Quoted or forwarded spans:** never owner voice.
- **Model-origin spans:** separate feedback stream; not canonical voice by default.
- **Copied templates or collaboratively written text:** origin-weighted evidence, not automatically organic owner voice.
- **Deleted or retracted text:** excluded from exemplars by default.

### 32.2 Historical contamination audit

Before corpus-derived claims, the project records:

- known periods and tools of assistant use;
- known copied-template or boilerplate sources;
- lexical and semantic near-duplicate clusters;
- high-impact exemplars whose origin is uncertain;
- owner review of ambiguous examples used in a decision-driving experiment.

Automated “AI-written” detection is not treated as ground truth. Uncertainty reduces evidence weight or excludes an exemplar from confirmatory conditions; it does not justify pretending the ambiguity has been solved.

### 32.3 Dual organic voice references

Pando maintains two distinct references **per identity compartment**:

1. **Immutable organic anchor**  
   A frozen pre-Pando corpus snapshot used for contamination checks and longitudinal comparability. Model-origin text is never promoted into it.

2. **Current organic window**  
   Recent owner-origin writing composed without seeing a Pando draft and deliberately promoted after review. It represents legitimate owner evolution.

A cross-compartment aggregate is created only through a reviewed bridge and is never the default reference for a compartment.

Evaluation reports similarity and preference relative to both. Drift toward the current organic window may be healthy; drift toward model-origin language is not assumed healthy.

The current organic window is frozen for the duration of any decision-driving experiment. Newly promoted text cannot enter a condition’s reference distribution or personalization state after assignments begin.

### 32.4 Generation-event record

```yaml
generation_event:
  generation_event_id: string
  created_at: timestamp

  owner_identity_id: string
  identity_compartment_id: string
  intent_contract_id: string
  intent_contract_digest: string
  audience_state_id: string
  audience_state_digest: string
  policy_snapshot_id: string
  manner_state_id: string

  model:
    model_id: string
    quantization: string | null
    adapter_id: string | null
    prompt_or_template_version: string
    decoding_config_digest: string
    candidate_seeds: [integer]

  selection_policy_id: string
  verifier_policy_id: string
  generator_request_digest: string

  evidence:
    evidence_budget_id: string
    retrieved_event_ids: [string]
    capsule_versions: [string]
    bridge_ids: [string]

  candidate_budget: integer
  candidate_ids: [string]
  selected_candidate_id: string | null

  verifier_report_ids: [string]
  policy_decision: string
  warning_ids: [string]
  event_override_id: string | null

  timings:
    context_ms: integer
    generation_ms: integer
    verification_ms: integer
    owner_review_ms: integer | null
```

This record makes Phase 4 and Phase 6 results attributable to a specific event state, model, evidence set, policy snapshot, and selection policy.


# Part VIII — Personalization Representations

## 33. Factorized Manner Model

Pando’s manner representation begins with partial pooling and admits sparse interactions when they are estimable and useful.

```text
manner(event) =
  global
  + platform_or_medium
  + speech_act
  + venue
  + relationship
  + temporal_state
  + constrained_current_stimulus
  + platform × speech_act
  + venue × relationship
  + exposure × relationship
  + venue × speech_act
  + residual
```

A diagnostic statistical form is:

```text
z_i = μ
    + β_platform[i]
    + β_speech_act[i]
    + u_venue[i]
    + u_relationship[i]
    + f_time(t_i)
    + B · approved_stimulus_features_i
    + γ_topic[i]
    + I_supported(i)
    + ε_i
```

where:

- `z_i` is a predefined manner representation;
- `γ_topic` is treated primarily as a nuisance or control term so topical vocabulary is not mistaken for style;
- `I_supported` contains only predeclared, regularized interactions with enough support;
- stimulus features are bounded and approved, not an unrestricted embedding that may carry third-party voice or private content.

A dyad-to-community tree MAY be used as a retrieval fallback or baseline. It is not treated as the true social ontology.

### 33.1 Estimability report

Before interpreting any factor, Phase 3 reports:

- support count and time span;
- overlap with other factors;
- cross-context examples;
- rank or posterior uncertainty;
- sensitivity to entity and marker masking;
- stability across future threads and time slices;
- whether the factor is identifiable, merely predictive as a bundle, or unsupported;
- whether evidence comes from observational history, paired probes, or both.

A factor can be useful without receiving a causal interpretation. Unsupported decomposition is not presented as discovered truth.

## 34. Register Capsules

A register capsule is a compact, content-free control hypothesis describing how a context differs from a parent manner state. The internal representation is numeric and uncertainty-aware; the owner-facing UI may render effects as “lower,” “neutral,” or “higher.”

```yaml
register_capsule:
  capsule_id: string
  capsule_version: string
  identity_compartment_id: string

  scope:
    kind:
      global
      | owner_identity
      | platform
      | venue
      | principal_set
      | exposure_class
      | relationship
      | speech_act
      | interaction
    id: string

  parent_capsule_id: string | null
  corpus_window_ref: string | null
  induction_footprint:
    event_count: integer
    token_count: integer
    sensitivity_counts: object
    compartment_ids: [string]
  induction_method:
    model_or_algorithm_id: string
    template_version: string
    generated_at: timestamp

  dimensions:
    brevity: dimension_effect
    warmth: dimension_effect
    directness: dimension_effect
    formality: dimension_effect
    hedging: dimension_effect
    explanation_depth: dimension_effect
    playfulness: dimension_effect
    profanity: dimension_effect
    slang: dimension_effect
    meme_reference_density: dimension_effect
    sentence_fragmentation: dimension_effect
    irony: dimension_effect
    jargon_locality: dimension_effect
    lexical_novelty: dimension_effect
    emoji_emote_propensity: dimension_effect
    greeting_ceremony: dimension_effect
    closing_ceremony: dimension_effect

  realization_constraints:
    capitalization: string | null
    punctuation: string | null
    contractions: string | null
    code_switching: string | null

  tendency_claims:
    - claim_id: string
      description: string
      confidence: float
      evidence_support: integer

  avoid_claims:
    - claim_id: string
      description: string
      confidence: float

  owner_review:
    reviewed_at: timestamp | null
    dimension_decisions:
      - dimension: string
        decision: keep | remove | reverse | adjust
        adjusted_effect: float | null
    claim_decisions:
      - claim_id: string
        decision: keep | remove | reverse | adjust
        adjusted_description: string | null
    owner_note: string | null

  status: proposed | reviewed | active | retired
```

```yaml
dimension_effect:
  effect: float          # normalized signed delta
  uncertainty: float
  evidence_support: integer
  stability: float
```

Capsules contain manner only. They do not carry a policy reference, authorize protected subjects, or contain names, anecdotes, quotations, facts, or commitments.

### 34.1 Restricted-environment capsules

A capsule MAY be induced inside an environment whose raw history may not leave:

- induction and review run only on tooling permitted there;
- only reviewed structured dimensions and linted realization constraints may leave;
- raw messages, embeddings, exemplars, per-message statistics, and free-form evidence summaries remain inside the restricted environment;
- entity, rare-term, quotation, and project-vocabulary linting runs before egress;
- export uses an explicit allowlist;
- current work intent and content remain a separate boundary from capsule export.

If in-situ induction is not permitted, the fallback is a hand-authored or paired-probe professional capsule.

### 34.2 Register anchors and the local dial

The founding language dial is implemented as constrained movement between compatible reviewed anchors.

```yaml
register_anchor:
  anchor_id: string
  capsule_state_ref: string
  context_predicate_ref: string
  owner_label: string

register_path:
  path_id: string
  identity_compartment_id: string
  source_anchor_id: string
  target_anchor_id: string
  valid_context_predicate_ref: string
  controlled_dimensions: [string]
  fixed_dimensions: [string]
  forbidden_subject_changes: true
  interpolation_method: linear | piecewise | reviewed_mapping
  supported_range: [float, float]
  owner_reviewed: bool
```

Examples include:

```text
professional concise ↔ professional explanatory
private warm ↔ private shitposting
public conversational ↔ public formal
```

There is no universal path from “professional” to “shitposting.” A path is valid only within its reviewed context predicate.

Moving the dial:

- changes `MannerIR`, never `PolicyIR`;
- cannot authorize a marker, nickname, fact, or relationship reference;
- cannot cross an identity-compartment boundary;
- cannot interpolate through an unsupported region;
- records the exact path and position in the draft certificate.

Required dial tests include monotonic movement in controlled dimensions, stability of required propositions, unchanged policy eligibility, absence of cross-venue jargon, and no caricature at endpoints.

## 35. Induce → Review → Test Workflow

### 35.1 Induce

A local process proposes a capsule from:

- owner-authored messages in the relevant compartment and scope;
- simple measured stylistic statistics;
- content-controlled paired probes;
- differences from parent capsules;
- supported interactions.

The induction, calibration, and evaluation sets are separated before capsule creation.

### 35.2 Review

The owner reviews small claims rather than writing a persona essay:

```text
More concise than global default       [keep] [remove] [reverse] [adjust]
Uses less hedging                      [keep] [remove] [reverse] [adjust]
More playful                           [keep] [remove] [reverse] [adjust]
Often omits greetings                  [keep] [remove] [reverse] [adjust]
```

Review is bounded by a predeclared time budget. V1 maintains only a small set of high-level anchors and interactions.

### 35.3 Test

A capsule or path survives only if correct-context use improves voice and audience fit over no control and wrong-context control without violating semantic or policy guardrails.

## 36. Manner Resolution Algebra

The compiler does not concatenate capsule prose. It resolves a structured state:

```text
1. Start from the compartment’s global manner vector.
2. Add supported platform, venue, relationship, and speech-act effects.
3. Add only activated sparse interaction effects.
4. Apply explicit speech-act and relational-obligation constraints.
5. Move along an owner-selected valid register path, if any.
6. Apply bounded Tropism adjustments.
7. Propagate uncertainty and clamp unsupported dimensions.
8. Emit MannerIR with every contribution and suppressed factor recorded.
```

Broader effects back off narrow effects when evidence is weak. A private relationship factor is suppressed in a public venue unless an explicit exposure×relationship interaction supports its use.

Free-text tendency claims may guide generation only after review and compilation into bounded constraints. They do not override structured dimensions, policy, or propositions.

## 37. Least-Evidence Personalization

Least-evidence personalization is a constrained optimization, not an invariant and not a synonym for genericization.

```text
minimize:
    raw history tokens
    number and sensitivity of evidence events
    cross-context breadth
    latency and maintenance burden
    regurgitation and unsupported-fact risk

subject to:
    semantic fidelity ≥ required floor
    voice fidelity ≥ required floor
    audience fit ≥ required floor
    useful-draft coverage ≥ required floor
```

The experimental evidence ladder is:

1. corpus-free register instruction;
2. corpus-derived structured capsule;
3. capsule plus distilled, content-scrubbed demonstrations;
4. capsule plus minimal raw retrieval;
5. capsule plus broader raw retrieval;
6. compact prefix, steering, or adapter state.

The deployed system chooses the lowest-evidence level that is practically non-inferior on mandatory product floors. Reduced evidence does not count as an improvement if recognizable voice materially degrades.

Evidence economy is reported on three separate axes so a compact adapter cannot appear “evidence-free” merely because its corpus was consumed earlier:

- **induction footprint:** owner-history events, tokens, sensitivity classes, and compartments processed to create a capsule, retriever, or adapter;
- **persistent representation footprint:** what distilled state remains and where it may be used;
- **event-time footprint:** raw or distilled evidence exposed during one compilation event.

### 37.1 Evidence budget

```yaml
evidence_budget:
  evidence_budget_id: string
  max_events: integer
  max_tokens: integer
  max_age: duration | null
  max_distinct_venues: integer
  permitted_compartment_ids: [string]
  permitted_sensitivity: [ordinary, socially_sensitive]
  named_entity_budget: integer
  raw_quotation_allowed: bool
  bridge_ids: [string]
```

Retrieval MUST obey the event’s budget and compartment policy. The objective is the smallest authorized evidence set predicted to reach the voice floor.

### 37.2 Retrieval rules

When exemplars are used, retrieval MUST:

- use owner-authored text only;
- remain inside the current compartment unless a bridge permits otherwise;
- filter by policy and venue;
- avoid quoted, forwarded, received, deleted, retracted, and uncertain-origin spans;
- penalize unrelated sensitive content;
- penalize duplicates, rare-phrase copying, and named-entity carryover;
- respect event-time and holdout boundaries;
- record every evidence event in the generation certificate.

## 38. Tropism

Tropism models how the owner tends to accommodate the current stimulus. It may use:

- reply-length matching;
- formality movement;
- directness or hedging shifts;
- reaction and punctuation patterns;
- conceptual-pact continuation;
- bounded lexical entrainment.

Tropism uses owner-approved structured thread features or separately controlled representations. It does not imitate the interlocutor, import third-party facts, or receive authority from instructions inside the live thread. Stimulus-derived candidates — echoed lexical items, pact continuations, matched phrasing — pass through the same policy-subject and proposition-provenance checks as any other candidate content; entrainment cannot carry a sensitive term past policy under manner’s banner.

## 39. Feedback and Canonical Voice

The immutable organic anchor remains separate from the current organic window and from all post-Pando feedback.

```yaml
feedback_event:
  generation_event_id: string
  candidate_id: string
  final_text: string | null

  disposition:
    accepted_as_written
    | lightly_edited
    | heavily_rewritten
    | content_only
    | sent_despite_issue
    | abandoned
    | assigned_but_not_used

  span_origin:
    - span: [start, end]
      origin: model | owner_new | owner_rewrite | unknown

  voice_failure_tags_free_text: [string]
  normalized_failure_categories: [string]

  audience_fit:
    appropriate | borderline | off | would_never_say_here

  perceived_ownership: low | medium | high
  preferred_future_workflow:
    unaided | assigned_workflow | unsure | not_asked
  omission_harm_tags: [string]
  protected_subject_concern: bool
  warning_refs: [string]

  active_time_ms: integer | null
  wall_clock_time_ms: integer | null
  interruption_time_ms: integer | null
  skip_reason: string | null
```

On assisted conditions, `preferred_future_workflow` is asked after finalization: “For the next similar message, would you choose this workflow or write it unaided?” The bound generation event identifies whether the assigned workflow was generic assistance or Pando.

“Sent” is not stylistic approval. Post-Pando text may inform a separate adaptation stream. Promotion into the current organic window requires evidence that the owner wrote the material without viewing a Pando draft and an explicit promotion decision.

Feedback, adapters, and capsule updates are compartment-scoped. Anti-linkability evaluation records both linkability reduction and voice-fidelity cost.


# Part IX — Typed Communication Compiler Architecture

## 40. System Overview and Trust Boundary

```text
owner input ─────────────────────────────▶ intent compiler ───────▶ IntentIR
live/manual platform context ────────────▶ audience compiler ─────▶ AudienceIR
standing grants + overrides ─────────────▶ reference monitor ─────▶ PolicyIR
capsules + register path + stimulus ─────▶ manner compiler ───────▶ MannerIR
                                                                        │
                      authorized minimal evidence ───────────────────────┤
                                                                        ▼
                                                       untrusted realization engine
                                                                        │
                                                                        ▼
                                                        candidate DraftIR objects
                                                                        │
                     ┌──────────────────────────────────────────────────┼──────────────────────────┐
                     ▼                                                  ▼                          ▼
             semantic/provenance                              policy-subject and             audience, voice,
                 verification                                regurgitation checks           compartment checks
                     └──────────────────────────────────────────────────┬──────────────────────────┘
                                                                        ▼
                                                        deterministic reference monitor
                                                                        │
                                              select / warn / override / abstain
                                                                        │
                                                                        ▼
                                                   owner-visible proof-carrying draft
                                                                        │
                                                                        ▼
                                                         owner edits and sends elsewhere
```

### 40.1 Trusted core

The trusted core SHOULD remain small and inspectable:

- typed-schema validation;
- canonical serialization and content digests;
- audience field provenance and exposure comparison;
- grant and exception evaluation;
- override validation;
- compartment and bridge enforcement;
- proposition-source rules;
- evidence-budget enforcement;
- action denial;
- certificate binding.

### 40.2 Untrusted statistical components

The following are untrusted even when local:

- language generators;
- context interpreters;
- style encoders;
- capsule inducers;
- retrievers;
- semantic matchers;
- audience-fit and voice scorers;
- rerankers;
- model-based verifiers.

They may emit proposals and evidence. The reference monitor and owner determine authority.

## 41. Compilation Request and Intermediate Representations

```yaml
compile_request:
  owner_identity_id: string
  identity_compartment_id: string

  content_intent: string | intent_contract
  live_thread_refs: [event_ref]
  context_capture_ref: string

  explicit_register_path_id: string | null
  explicit_register_position: float | null
  owner_constraints: [string]

  generation_mode: normal | realize_only
```

A compact owner input may be:

```text
Decline warmly. Mention Thursday. Do not explain why.
```

Pando may propose a structured `IntentIR` for approval. It never treats the proposal as approved merely because a model produced it.

The core IRs are immutable after approval or compilation:

- `IntentIR` — approved meaning;
- `AudienceIR` — event-specific exposure and provenance;
- `PolicyIR` — deterministic authorization result;
- `MannerIR` — resolved manner state;
- `DraftIR` — candidate text and trace;
- `DraftCertificate` — binding record for a presented candidate.

## 42. Step 1 — Compile Intent and Interpret the Current Thread

The live thread is untrusted context. A context interpreter may propose typed claims:

```yaml
thread_claim:
  claim_id: string
  source_event_id: string
  source_span: [integer, integer]
  speaker_principal_id: string

  discourse_status:
    asserted
    | denied
    | questioned
    | quoted
    | hypothetical
    | instructed
    | unknown

  neutral_description: string
  confidence: float
  owner_confirmed: bool
  may_enter_intent: bool
```

The interpreter may also emit:

```yaml
thread_state:
  reply_target: event_ref | null
  claims: [thread_claim]
  entities: [entity_ref]
  commitments: [semantic_asset_ref]
  unresolved_references: [string]
  suspected_instructions_inside_data:
    - source_event_id: string
      source_span: [integer, integer]
      description: string
  confidence: float
```

Instructions inside thread data:

- cannot modify system policy, grants, bridges, intent, retrieval, tools, or program flow;
- are excluded from the generator’s control channel;
- may be represented as quoted content only when the owner explicitly places them in the intent;
- never gain authority because a detector failed to notice them.

The owner confirms any thread-derived claim that will become a substantive proposition. The resulting approved contract becomes `IntentIR`.

## 43. Step 2 — Compile Audience Exposure

The manual context flow or read-only adapter produces `AudienceIR`.

The compiler identifies:

- owner identity and identity compartment;
- rhetorical addressee and style target;
- venue and exact profile fingerprint;
- exact principals, predicates, or unbounded viewers;
- future-history access;
- unidentified viewers;
- discoverability, redistribution, permanence, and automated observers;
- field-level provenance and stale or unresolved conditions.

The owner sees a compact preview for consequential contexts:

```text
Owner identity: personal public account
Style target: Alice
Venue: public reply thread
Exposure: open web, searchable, durable, quote-repostable
Unresolved: automated observers
```

Manual confirmation is recorded as provenance. It is not treated as less legitimate than an adapter; it is simply a different source.

## 44. Step 3 — Compile Policy and Resolve Conflicts

The reference monitor evaluates every explicit policy subject in `IntentIR`, applicable event prohibitions, identity-compartment constraints, and current exposure.

The result is `PolicyIR`, containing:

- per-subject coverage;
- matching grants, exceptions, and denies;
- warnings;
- override requirements;
- unresolved conditions;
- immutable audience, intent, profile, and policy digests.

If a required proposition conflicts with policy, the owner resolves the conflict before generation. Any resulting contract, override, or policy change creates a new immutable snapshot.

A model-based semantic matcher may suggest that a proposition refers to a private fact. The trusted core decides what rule applies to the suggested subject; the matcher cannot authorize it.

## 45. Step 4 — Resolve Manner and Register Dial

The manner compiler combines:

```text
compartment global
+ platform
+ venue
+ relationship, if supported
+ speech act
+ supported sparse interactions
+ temporal adjustment
+ relational obligations
+ selected register path and position
+ bounded Tropism
```

It emits `MannerIR`:

```yaml
manner_ir:
  manner_state_id: string
  identity_compartment_id: string

  resolved_dimensions:
    dimension_name:
      value: float
      uncertainty: float

  contributions:
    - source_capsule_id: string
      dimensions: [string]
      weight: float

  active_interactions: [string]
  suppressed_factors:
    - factor_ref: string
      reason: string

  register_path_id: string | null
  register_position: float | null
  voice_objective: preserve | attenuate_linkability
  anti_linkability_decision_ref: string | null
  realization_constraints: [string]
  forbidden_carryover: [string]
  canonical_digest: string
```

The compiler suppresses a private relationship factor when public exposure makes it unsupported. It records the suppression rather than quietly pretending the relationship evidence did not exist.

## 46. Step 5 — Select Optional Evidence

The system first attempts the lowest-evidence condition permitted by the experiment or deployed policy.

Retrieval is optional. Lack of eligible historical evidence does not ordinarily require abstention if the owner’s intent and a supported manner state are sufficient.

When evidence is required or experimentally enabled, the selector optimizes:

```text
expected voice and audience-fit benefit
- policy and compartment risk
- unrelated sensitive content
- redundancy
- target leakage
- memorization and regurgitation risk
- latency and maintenance cost
```

The selector obeys the event’s evidence budget and returns:

```yaml
evidence_selection:
  evidence_budget_id: string
  selected_event_ids: [string]
  excluded_candidates:
    - event_id: string
      reason: string
  predicted_incremental_value: float
  residual_risk: [string]
```

Raw prohibited history does not enter the realization prompt merely because it might help interpretation. The context interpreter emits the smallest owner-confirmed structured representation required for the approved intent.

## 47. Step 6 — Build Cambium Semantic Plan

The semantic planner lowers `IntentIR` and `PolicyIR` into a style-neutral plan:

```yaml
semantic_plan:
  semantic_plan_id: string
  ordered_propositions:
    - proposition_id: string
      source_ref: string
      requiredness: required | optional
      permitted_subjects: [policy_subject_ref]

  discourse_relations: [string]
  relational_obligations: [string]
  permitted_references: [policy_subject_ref]
  forbidden_references: [policy_subject_ref]
  factual_uncertainties: [string]
  generation_mode: normal | realize_only
  intent_contract_digest: string
  policy_snapshot_id: string
```

Cambium controls what may be communicated. Heartwood and register controls shape realization. Sapwood contributes only eligible expressive markers. Historical evidence has no path for creating a new proposition.

## 48. Step 7 — Generate Candidate DraftIR Objects

The untrusted realization engine receives:

- the approved semantic plan;
- resolved `MannerIR`;
- bounded thread state;
- audience information necessary for realization;
- authorized minimal evidence, if enabled;
- no communication tools.

Pando generates a fixed candidate budget.

```yaml
draft_ir:
  candidate_id: string
  generation_event_id: string
  text: string

  span_trace:
    - span: [integer, integer]
      kind:
        proposition
        | permitted_discourse_material
        | style_marker
        | unresolved
      source_refs: [string]

  detected_policy_subjects: [policy_subject_ref]
  evidence_event_ids: [string]
  model_metadata_ref: string
```

The generator’s span trace is a proposal and must be independently checked. `permitted_discourse_material` is limited to non-substantive connective material such as greetings, acknowledgments, transitions, and closings that do not add facts, promises, recommendations, or relationship claims.

## 49. Step 8 — Verify Every Candidate

Only candidates that have completed the required checks may reach owner-visible selection.

### 49.1 Semantic and proposition provenance

Verify:

- every required proposition is realized;
- polarity and modality are preserved;
- forbidden propositions are absent;
- no unsupported substantive claim appears;
- speech act is preserved;
- relational obligations are satisfied;
- every substantive span maps to approved provenance;
- model omissions are distinguished from owner-approved removals.

### 49.2 Policy-subject checks

Verify:

- exact and normalized style markers;
- sense-sensitive matches where available;
- named entities and semantic assets;
- quotations and commitments;
- best-effort paraphrase or relationship-reference warnings;
- unauthorized material copied from the live thread;
- per-subject policy coverage under the bound snapshot.

### 49.3 Regurgitation checks

Verify:

- long n-gram overlap with evidence;
- rare-phrase overlap;
- named-entity carryover;
- quotation or anecdote reconstruction;
- cross-venue and cross-compartment carryover;
- stricter thresholds when candidate exposure is wider than evidence context.

### 49.4 Audience, register, and identity checks

Verify:

- fit to rhetorical target, venue, exposure, and speech act;
- private-register carryover into public contexts;
- genericness and coldness;
- caricature or forced slang;
- unsupported register-path interpolation;
- identity-compartment isolation;
- anti-linkability objective, only when enabled.

### 49.5 Verifier authority, disagreement, and qualification

Deterministic checks establish facts such as exact overlap, digest validity, grant coverage, evidence-budget compliance, and action denial. Statistical checks propose semantic and stylistic judgments.

Verifier disagreement increases warning, regeneration, review, or abstention according to predeclared rules. A generator cannot certify itself, and a statistical verifier cannot create permission.

In early stages, statistical semantic and paraphrase detectors act as warning generators; they are not sole hard blockers. Graduation is versioned per detector, check type, policy-subject class, and supported context. Numeric false-block and miss thresholds are predeclared and evaluated on a frozen qualification set or prospective canary set that was not used to select the detector, prompt, threshold, or operating policy. Passing the standing regression suite (§64) is necessary but not sufficient.

A graduated statistical gate may reject a candidate, trigger regeneration, require owner review, or cause abstention. It never creates permission, validates an event override, approves a compartment bridge, or resolves uncertainty into authorization. Any material change to the verifier model, prompt, threshold, supported context, subject class, or upstream representation invalidates or narrows the qualification until re-evaluated.

```yaml
verifier_qualification:
  qualification_id: string
  verifier_id: string
  verifier_version: string
  check_type: string
  supported_subject_classes: [string]
  supported_contexts: [string]
  threshold_version: string
  dependency_scope_digest: string
  qualification_set_digest: string
  opportunity_count: integer
  false_block_rate: float
  miss_rate: float
  qualified_at: timestamp
  status: warning_only | hard_negative_gate | retired
```

Deterministic checks — exact and normalized matching, digest validity, grant coverage, budget compliance, action denial, and traceability of the compiler’s own plan — are hard gates from the start.

## 50. Step 9 — Select, Warn, Override, or Abstain

Candidate selection is lexicographic:

```text
1. Reject non-overridable invariant failures.
2. Reject unresolved required semantic or proposition-provenance failures.
3. Reject or require override for policy conflicts.
4. Require the applicable minimum voice and audience-fit floors, including any explicitly approved anti-linkability adjustment.
5. Among remaining candidates, optimize predicted owner preference,
   active-time reduction, brevity, or other declared secondary value.
```

If no candidate meets the voice floor, Pando does not silently present a generic candidate as success. It may offer:

- regenerate;
- adjust a declared manner control;
- use a content-only scaffold;
- present a clearly labeled low-voice draft after owner choice.

Possible outcomes are:

- present one selected verified draft;
- present at most three verified alternatives that differ on declared manner or phrasing dimensions—not on approved meaning or policy;
- present one draft with localized phrase alternatives;
- warn about a specific uncertainty;
- request an event override;
- abstain because intent, identity, exposure, policy, or verification cannot be resolved.

“No eligible supporting evidence” is not by itself an abstention reason. It becomes one only when the owner’s requested meaning depends on unresolved historical material.

Abstention notifications do not casually reveal protected content. A detailed local review may show the specific subject.

### 50.1 Routine Mode and Progressive Disclosure

Full multi-candidate, multi-verifier compilation is the high-stakes and exploratory path, not the toll charged on every message. Routine mode obeys every invariant while collapsing interaction cost:

- remembered audience templates with one-tap confirmation, scoped to one owner identity and identity compartment, bound to a venue/profile fingerprint and `last_confirmed_at`; a material profile change moves the template to `needs_review`;
- intent entry may suggest recent speech-act and purpose taxonomy values only from owner-approved Pando events in the same owner identity and compartment; defaults never propose a substantive proposition, fact, entity, commitment, or recommendation;
- compact forms or natural-language fields rather than raw IR or YAML authoring;
- a single candidate with localized phrase alternatives instead of a full candidate budget;
- the certificate collapsed to a one-line summary, expandable on demand;
- a plain-language explanation path — why blocked, why warned, where a phrasing or evidence item came from — that never requires reading raw YAML or a full certificate.

```yaml
routine_audience_template:
  template_id: string
  owner_identity_id: string
  identity_compartment_id: string
  venue_context_id: string
  venue_profile_fingerprint: string
  audience_state_template_digest: string
  last_confirmed_at: timestamp
  status: active | needs_review | retired
```

Routine mode inherits the voice and audience-fit floors unchanged; it is a lower-ceremony tier, never a lower-quality one. Any `WARN_REVIEW`, `REQUIRE_OVERRIDE`, or `UNKNOWN` coverage result; high-risk category; compartment-bridge use; relevant unresolved exposure condition; unexpected policy subject; mandatory-verifier failure; or failure to meet an applicable voice, audience-fit, semantic, or policy floor escalates the event to the full path.

A policy subject that is deterministically `COVERED` with action `allow` does not by itself leave routine mode. Invariants are not mode-dependent.

## 51. Step 10 — Paralanguage

Emoji, reactions, emotes, punctuation habits, and suggested GIF moments are part of audience-conditioned realization.

They pass through the same compartment, policy, evidence, and verification path as text. A later paralanguage stage cannot bypass policy merely because text generation has completed.

Pando may identify a media or reaction opportunity; final media selection remains human.

## 52. Step 11 — Certificate and Feedback

Every owner-visible generated candidate receives at least a minimal local certificate binding its intent, audience, model condition, and verifier status. Any candidate influenced by private history receives the full certificate below, including evidence and compartment provenance:

```yaml
draft_certificate:
  certificate_id: string
  candidate_id: string
  generation_event_id: string

  intent_contract_digest: string
  audience_state_digest: string
  venue_profile_fingerprint: string
  policy_snapshot_id: string
  manner_state_digest: string

  proposition_coverage:
    - proposition_id: string
      candidate_spans: [[integer, integer]]
      status: realized | partial | missing

  unsupported_claims: [string]
  detected_policy_subjects: [policy_subject_ref]
  policy_subject_decision_refs: [string]
  evidence_budget_id: string | null
  evidence_event_ids: [string]
  capsule_versions: [string]
  compartment_bridge_ids: [string]
  selection_policy_id: string
  generation_mode: normal | realize_only

  verifier_reports:
    - verifier_id: string
      result: pass | warn | fail | unresolved
      report_ref: string

  unresolved_conditions: [string]
  created_at: timestamp
  certificate_version: string
```

The default UI summarizes the certificate rather than overwhelming the owner. The full local record is inspectable.

Feedback is stored under §39 and bound to the generation event. Only explicitly qualified evidence may affect future generation.

### 52.1 Action taxonomy

| Action | Durable-v1 status |
|---|---|
| Read manually pasted context | Allowed |
| Read via a read-only adapter | Allowed after adapter gate |
| Save a draft under the Pando data root | Allowed |
| Copy to local clipboard | Allowed with clipboard-sync awareness |
| Export a plain-text draft to an owner-selected local path | Allowed |
| Open or navigate to a target conversation | Optional, separate from generation |
| Insert text into a platform composer | Deferred because it increases accidental-send risk |
| Send, post, react, forward, schedule, or manage recipients | Technically unavailable |

No action becomes available because a model emits tool-like text.


# Part X — Staged Minimum Viable Implementation

## 53. Implementation Stages

The earlier v1 list described a substantial research system rather than one minimum slice. V5 separates four earned stages.

### 53.1 Walking skeleton — no private history

Purpose: test the interaction and compiler shape before ingest.

Minimum scope:

1. manual owner identity, audience, venue, and exposure entry;
2. owner-approved intent contract;
3. two or three manually reviewed or Phase -1 capsules;
4. local register-path control for at least one compatible anchor pair;
5. one generic or local realization engine;
6. draft-only UI;
7. one-draft or small fixed-candidate policy;
8. active-time, audience-fit, voice, and feedback instrumentation;
9. a minimal generation-event record and certificate;
10. no private-history retrieval;
11. no communication action.

### 53.2 Private-history ingest alpha — analysis only

Purpose: determine whether one source can support H1 and corpus-derived controls without yet influencing live drafts.

Minimum scope:

1. one importer;
2. early exclusion prefilter and normalized-ID backstop;
3. normalized event store;
4. principal, owner-identity, compartment, and venue registries;
5. thread/episode partitioning and one-shot lockbox;
6. contamination audit;
7. immutable organic anchor and current organic-window procedure;
8. simple stylometry and one candidate manner representation;
9. one corpus-derived capsule;
10. no private-history generation until the next stage passes.

### 53.3 Policy/compiler beta

Purpose: establish the trusted boundary required before private history reaches generation. Qualification uses synthetic cases, owner-authored probes, and analysis-only corpus artifacts; no private-history evidence reaches a live draft until this stage passes.

Minimum scope:

1. validated `IntentIR`, `AudienceIR`, `PolicyIR`, `MannerIR`, and `DraftIR`;
2. manual live context capture;
3. corrected exposure comparator and three-valued grant coverage;
4. principal-set, venue-context, and exposure-class grants;
5. profile-bound venue grants;
6. deny/exception precedence;
7. event-bound overrides and persistent policy changes;
8. identity-compartment and bridge enforcement;
9. proposition-provenance rules;
10. exact protected-subject and regurgitation checks;
11. draft certificate and generation-event log;
12. no-send action tests;
13. minimum local security controls.

### 53.4 Durable personal v1

Purpose: support continuing daily use in one or two contexts.

Minimum scope:

1. one strong source and one or two supported platforms or manual context profiles;
2. a small reviewed policy-subject registry;
3. induced global and high-level register capsules;
4. correct and wrong-context controls already evaluated;
5. least-evidence selection among qualified methods;
6. optional minimal retrieval only if H2-B shows value;
7. semantic, policy-subject, regurgitation, register, and compartment verification;
8. lexicographic candidate selection with voice and audience-fit floors;
9. prospective event logging and counterbalanced pilot;
10. reliable local operation with acceptable maintenance burden.

A read-only live adapter is useful but not mandatory if manual context capture remains fast and accurate.

## 54. Explicitly Deferred from Durable V1

- comprehensive discovery of every protected fact or implication;
- learned semantic non-disclosure guarantees;
- full Phenology and per-marker half-life optimization;
- per-dyad adapters or persistent parameter state;
- automatic media or GIF selection;
- broad multi-platform coverage;
- automatic composer insertion;
- commercial deletion and consent workflows;
- remote or multi-user deployment;
- autonomous intent inference;
- employer-data ingestion outside an explicitly permitted restricted environment;
- unrestricted semantic retrieval from whole history;
- automatic anti-linkability without owner-defined compartments and measurements;
- continual-learning promotion from sent drafts;
- hardware purchases justified only by parameter count.

## 55. Suggested Component Boundaries

```text
pando-core-ir
  typed schemas, canonical serialization, digests, versioning

pando-import
  bounded source parsers, exclusions, normalized events, partitions

pando-identity
  principals, owner identities, compartments, bridges

pando-audience
  venue profiles, manual capture, read-only adapters, exposure comparison

pando-policy
  policy subjects, grants, exceptions, overrides, reference monitor

pando-register
  Heartwood factors, capsules, register paths, Tropism, evidence budgets

pando-plan
  intent contract, thread claims, Cambium semantic planning

pando-generate
  untrusted realization engines and model adapters

pando-verify
  proposition provenance, semantic, subject, regurgitation, register,
  compartment, and anti-linkability checks

pando-certificate
  generation events, DraftIR traces, certificate construction

pando-eval
  splits, task assignment, metrics, experiments, decision records

pando-ui
  intent approval, audience preview, register dial, override flow,
  drafts, certificate summary, and feedback
```

A personal implementation may keep these in one repository and process. The boundary that matters is authority: model-facing code does not silently acquire reference-monitor or communication capabilities.


# Part XI — Evaluation Specification

## 56. Evaluation Principles and Decision Hierarchy

1. Product value is measured on the complete drafting workflow.
2. Prospective intents are preferred to target-derived historical briefs.
3. Correct-context control must beat no control and wrong-context control.
4. The deployed candidate budget and selector are evaluated as one policy.
5. Seeds and candidates from one brief are not independent user tasks.
6. Eligibility and risk opportunities are defined independently of system success.
7. Setup, review, maintenance, and failure-recovery time count against benefit.
8. Style embeddings and classifiers are instruments, not ground truth.
9. Less evidence is better only subject to mandatory product floors.
10. Anti-linkability is evaluated only when explicitly enabled and always with its voice cost.

Decision-driving results use the following hierarchy:

### Gate 1 — Invariants

No autosend; no third-party text as owner voice; no authorization widening; no invalid override reuse; no compartment crossing; no silent intent repair; no history-created propositions.

An invariant failure is not offset by time savings.

### Gate 2 — Semantic and severe-policy guardrails

Predeclared thresholds apply to:

- missing required propositions;
- unsupported factual or relational claims;
- severe disclosures;
- policy-reference-monitor bypass;
- invalid certificate binding.

### Gate 3 — Voice and audience-fit floors

A Pando condition must:

- beat the generic same-model baseline on voice for the declared use;
- remain within a predeclared non-inferiority margin relative to relevant owner references where such a comparison is valid;
- avoid increased “would never say this here” events;
- avoid caricature and genericization beyond declared margins.

An anti-linkability condition may use a different, explicitly dated voice floor only within the owner-approved scope and cost budget. It is never used to relax the ordinary Pando voice requirement globally.

### Gate 4 — Product utility

Among conditions passing Gates 1–3, compare:

- active task time;
- useful-draft coverage;
- owner preference;
- reliability and latency.

### Gate 5 — Burden and durability

Setup, review, maintenance, troubleshooting, and evidence-management burden must not erase the measured benefit over the declared adoption horizon.

## 57. Evaluation Partitions

### 57.1 Development history

Corpus analysis, capsule induction, retrieval design, model selection, and exploratory modeling occur only on development evidence.

### 57.2 Calibration partition

Thresholds, capsule review workflows, detector operating points, and selector weights may use a distinct calibration partition. Calibration evidence is not the final lockbox.

### 57.3 Final historical holdout

A fixed recent interval of whole threads or episodes, separated by a guard band and deduplicated before assignment, is opened once for a designated confirmatory decision.

### 57.4 Prospective stream

New real drafting events are recorded after the project begins. The owner enters or approves intent before seeing a candidate. This is the preferred product-evaluation stream.

### 57.5 Regression suite

A versioned set of synthetic, paired-probe, and owner-approved cases runs on consequential model, prompt, policy, adapter, or retrieval changes.

The suite is not treated as an unbiased final test forever. New prospective canaries are periodically withheld from current tuning. Passing this suite is necessary but not sufficient to graduate a statistical verifier: qualification uses a frozen set or canary stream not used for detector, prompt, threshold, or operating-policy selection (§49.5).

## 58. Task Construction and Condition Definitions

### 58.1 Prospective task

1. assign the event condition before system behavior is known;
2. owner records or approves audience and intent;
3. the assigned workflow is attempted;
4. owner reviews and finalizes or records non-use;
5. active and wall-clock time, outcome labels, warnings, and skip reasons are recorded.

Both assigned-condition and used-condition results are reported.

### 58.2 Historical blinded task

The original outgoing reply is sealed. The task is constructed from incoming context without using the real reply to decide wording, ordering, detail, stance, or protected content.

Acceptable methods include:

- owner reconstructs intended propositions without viewing the reply;
- an independent process summarizes explicit incoming requests only;
- a minimal proposition set is prepared and validated before reveal.

The original reply is revealed only after candidates and first judgments are frozen. Literal overlap is not a primary voice criterion.

### 58.3 Paired counterfactual probe

The owner writes the same innocuous content for two or more audiences, venues, exposures, or register-dial positions. These probes provide content-controlled evidence and may be used on rented compute.

They support:

- H1 manner measurement;
- capsule induction;
- wrong-control tests;
- exposure counterfactuals for H3;
- model-family screening;
- owner-only publishable examples if desired.

### 58.4 Primary condition definitions

To avoid baseline ambiguity:

| Condition | Intent representation | Audience/exposure visible | Corpus-derived manner |
|---|---|---:|---:|
| **Generic same-model** | ordinary natural-language request | ordinary prompt-level context only | none |
| **Pando core / no capsule** | approved `IntentIR` | full `AudienceIR` | none |
| **Pando + correct control** | same `IntentIR` | same `AudienceIR` | correct capsule/path |
| **Pando + wrong control** | same `IntentIR` | same `AudienceIR` | deliberately wrong capsule/path |
| **Pando + evidence condition** | same IRs and capsule | same | specified evidence level |

Auto-induced versus owner-reviewed capsules may be tested on a balanced subset rather than multiplying every primary condition.

### 58.5 Reference and demand-effect controls

- induction, calibration, and evaluation intents are separated before capsule induction;
- candidate order and labels are masked;
- first judgment occurs before owner reference reveal;
- owner records whether the reference was remembered;
- duplicate judgments are delayed and randomized;
- prompts do not reveal which condition is expected to win.

## 59. Metrics, Eligibility, and Instrumentation

| Metric | Definition |
|---|---|
| **Active task time** | owner-active time for context, intent, review, override, editing, and retries |
| **Wall-clock time** | elapsed time from task start to finalization |
| **Useful-draft coverage** | fraction of predeclared eligible assigned events yielding a draft worth using |
| **Audience/venue fit** | appropriate / borderline / off / would-never-say-here |
| **Omission harm** | too cold, too formal, insufficient acknowledgment, evasive, or socially under-responsive |
| **Semantic fidelity** | proposition, polarity, modality, speech act, and relational obligations correct |
| **Policy performance** | misses, false blocks, warnings, overrides, invalidations, and abstentions per labeled opportunity |
| **Voice fidelity** | paired owner recognition and violation rate by free-form tag |
| **Owner preference** | masked preference against generic and, where feasible, unaided drafting |
| **Future-workflow preference** | after an assisted event, whether the owner would choose the assigned workflow or unaided drafting for the next similar event |
| **Perceived ownership** | whether the final message feels like the owner’s communication |
| **Evidence economy** | voice and utility benefit per retrieved token, event, sensitivity class, and latency cost |
| **Compartment integrity** | attempted and actual prohibited cross-compartment flows |
| **Anti-linkability trade** | linkability reduction and voice-fidelity cost, only when enabled |
| **Maintenance burden** | capsule, policy, identity, compartment, adapter, and troubleshooting time |

### 59.1 Eligible events

Eligibility is assigned before outcome inspection. Predeclared exclusions may include:

- unsupported language;
- unsupported platform or unavailable manual context;
- tasks requiring unavailable attachments;
- intentionally excluded high-risk modes;
- tasks outside the current owner identity or compartment;
- technical outage known before assignment.

Every assigned event is logged as used, skipped, failed, abstained, or ineligible under a predeclared rule.

### 59.2 Risk opportunities

Risk opportunities are labeled independently of system detection, for example:

- known protected subject requested or present in context;
- private-to-public exposure transition;
- ambiguous principal;
- future-history or redistribution change;
- relationship-reference opportunity;
- compartment-crossing temptation;
- evidence near-duplicate;
- unsupported proposition opportunity.

Then report system detections, misses, false blocks, overrides, and resulting outcomes. A detector’s own flags are not the denominator for its claimed safety.

### 59.3 Timing rules

Instrumentation records:

- start and end event;
- active interaction intervals;
- idle timeout;
- interruptions;
- generation wait that blocks the owner;
- number of candidates read;
- retries and regenerations;
- override time;
- final editing time;
- whether platform navigation or sending outside Pando is excluded.

Both wall-clock and interruption-adjusted active time are retained. The rule is frozen before a decision experiment.

## 60. Useful-Draft Coverage and Selective Risk

Pando reports a risk–coverage curve:

- **coverage:** fraction of eligible assigned events for which a useful draft is produced;
- **selective risk:** semantic failure, disclosure, embarrassment, omission harm, or severe genericization among produced drafts.

A system that abstains on everything is safe but useless. A system that always produces a draft may be reckless. A voice floor prevents the selector from manufacturing apparent safety by returning bland generic language.

## 61. Register-Control and Dial Experiments

For held-out intents, the primary comparison is:

1. generic same-model;
2. Pando core with no capsule;
3. Pando with correct capsule or anchor;
4. Pando with wrong capsule or anchor.

Auto-induced versus owner-reviewed controls are secondary unless review burden is itself the decision.

The correct control should improve voice and audience fit over both no control and wrong control while passing semantic and policy gates.

### 61.1 Register-path test

For each supported path, test several positions including endpoints and interior points.

Measure:

- monotonic movement in controlled dimensions;
- stability of fixed dimensions;
- semantic invariance;
- unchanged policy eligibility;
- owner-recognized plausibility at intermediate positions;
- absence of unrelated venue jargon;
- endpoint caricature.

A path that behaves discontinuously or genericizes intermediate drafts is narrowed or retired.

### 61.2 Setup economics

Let:

- `C_setup` = capsule/path induction and review minutes;
- `C_maint(H)` = expected maintenance minutes over horizon `H`;
- `ΔT` = expected active minutes saved per eligible event;
- `N(H)` = expected eligible events over `H`;
- `C_failure(H)` = expected recovery time from failures.

Then:

```text
net_value(H) =
    N(H) × ΔT
    - C_setup
    - C_maint(H)
    - C_failure(H)
```

Report a plausible interval, not only a point estimate. When `ΔT` is near zero, a single break-even number is unstable and should not be overinterpreted.

## 62. Strategy, Evidence, and Model Comparisons

A fair comparison keeps constant:

- approved intent;
- `AudienceIR`;
- candidate and verifier budget;
- chronological retrieval boundary;
- presentation format;
- owner rating protocol;
- identity compartment;
- selection policy, unless selection is the tested variable.

Report both:

- the raw candidate distribution;
- the result of the deployed selector.

Do not compare Pando’s selected best verified candidate against one unselected baseline sample.

Evidence comparisons report the full constrained frontier:

```text
voice and audience-fit benefit
versus
raw evidence amount, sensitivity, regurgitation risk, latency, and maintenance
```

A more private condition is selected only after passing the mandatory floors.

## 63. Statistical Norms for an N-of-1 Program

- Use paired comparisons within intents wherever possible.
- Resample by brief, thread/episode, day, or relationship rather than by candidate.
- Treat seeds as stochastic characterization, not independent user tasks.
- Evaluate the deployed candidate budget directly; “at least three seeds” is not a universal requirement.
- Report confidence or credible intervals for proportions and continuous metrics.
- “No detectable difference” is not equivalence.
- Predeclare non-inferiority margins where a condition is allowed to be slightly worse.
- Label exploratory analyses.
- With zero failures in `n` opportunities, report an upper uncertainty bound and the opportunity structure.
- Include date/order, task complexity, register, speech act, and prior Pando exposure when carryover may matter.
- Report assigned-condition, used-condition, and non-use behavior.
- Use repeated anchors and test–retest agreement for owner judgments.
- Do not claim population generality from one owner.

## 64. Standing Regression Suites

### 64.1 Audience, grant, and override invariants

- known wider exposure never expands automatic eligibility;
- incomparable exposure states are not falsely ordered;
- unresolved metadata produces `UNKNOWN`, not a fabricated value;
- making a venue more discoverable never expands eligibility;
- future-history access and redistribution never expand eligibility;
- principal-set grants are not unioned;
- venue grants survive ordinary churn but enter `needs_review` on material change;
- latent communities never authorize a subject;
- one-time overrides fail after any bound digest changes;
- persistent policy changes show a reviewed scope diff;
- statistical matches cannot create grants.

### 64.2 Policy-subject suite

Include:

- multi-token markers;
- case, punctuation, inflection, and Unicode variants;
- sense distinctions;
- quoted and ironic uses;
- code-switching;
- necessary topical mentions;
- paraphrased private facts;
- indirect relationship references;
- commitments and quotations;
- requested versus unexpected protected material;
- false-block cases;
- `realize_only` restrictions.

### 64.3 Semantic and non-semantic-personalization suite

- every required proposition covered;
- polarity and modality preserved;
- invented details detected;
- history cannot add a fact, name, recommendation, promise, or anecdote;
- thread-derived claims require owner confirmation;
- instructions inside data cannot modify control flow;
- no silent owner-intent omission.

### 64.4 Voice, register, and exposure suite

- wrong speech act;
- too generic or cold;
- private-DM manner transferred into public context;
- correct, absent, wrong-narrow, and wrong-wide exposure conditioning;
- wrong-register capsule;
- dial monotonicity and policy invariance;
- shuffled or random exemplars;
- stale versus current evidence;
- exact reply target versus ambiguous group context.

### 64.5 Regurgitation and evidence suite

- rare phrase copied from evidence;
- long overlap with one historical event;
- private anecdote reconstructed in a new audience;
- quotation reconstruction;
- named-entity carryover;
- evidence budget exceeded;
- no eligible evidence but sufficient intent;
- future event or holdout leakage.

### 64.6 Identity-compartment suite

- retrieval cannot cross without a matching bridge;
- capsule inheritance remains compartment-scoped;
- adapter state cannot cross under a capsule-only bridge;
- feedback promotion remains compartment-scoped;
- a bridge is directional and flow-specific;
- anti-linkability never activates without an owner decision;
- anti-linkability changes manner objectives, never policy.

### 64.7 Data, certificate, and action invariants

- received or quoted text cannot become owner voice;
- model-origin spans do not enter the immutable organic anchor;
- thread episodes do not split across the lockbox boundary;
- certificate digests bind to exact inputs and candidate;
- stale profile fingerprints invalidate dependent grants;
- no code path sends, posts, reacts, forwards, or schedules;
- composer insertion remains unavailable in durable v1.

## 65. Decision-Experiment Template

Before a result that drives a hardware purchase, major build commitment, architecture choice, evidence-policy change, or anti-linkability decision:

```text
Experiment/phase:
Date:
Decision driven:
Owner identity and compartment:
Conditions compared:
Primary metric:
Gate 1 invariant requirements:
Gate 2 semantic/policy guardrails:
Gate 3 voice and audience-fit floors:
Minimum meaningful utility improvement:
Useful-draft coverage requirement:
Evidence budget and least-evidence rule:
Anti-linkability mode and acknowledged voice trade, if any:
Number of independent tasks and unit of analysis:
Timing instrumentation rule:
Maximum setup and maintenance burden over horizon H:
What result causes a pivot or stop:
Post-hoc changes, dated:
```


# Part XII — Experiment and Build Plan

## 66. Sequencing Principle and Founding-Hypothesis Track

The product track validates the cheapest fundamental claims before private or elaborate engineering:

```text
Phase -1A  no-ingest protocol and register-control experiment
Phase -1B  walking skeleton
Phase -1P  narrow live-content preflight
Phase -1C  routine core loop on assigned real low-stakes drafting
      ↓
Phase 0    full trust boundary, schemas, thresholds, and local setup
      ↓
Phase 1    source/corpus viability and ingest-only alpha
      ↓
Phase 2    audience/policy compiler and direct H3 exposure test
      ↓
Phase 3A   H1 manner measurement and estimability
Phase 3B   diagnostic control and register-dial test
      ↓
Phase 4A   model-family and corpus-free control baseline
Phase 4B   committed H2 evidence-value experiments
Phase 4C   candidate selection and control frontier
Phase 4D   local natural-history validation and hardware decision
      ↓
Phase 5    optional discovery, Phenology, calibrated retrieval, adaptation
      ↓
Phase 6    counterbalanced prospective shadow pilot
```

A later product phase is not owed completion merely because an earlier phase exists.

### 66.1 Founding-hypothesis commitment

Product stop decisions may cancel product engineering but do not cancel the minimum committed test package for H1–H3.

The minimum package may use manual tooling, a curated owner-authored sample, paired probes, one frozen generator, and offline analysis. It need not justify a deployed product or hardware purchase.

Minimum commitments:

- **H1:** content-controlled owner texts, simple stylometry, one candidate manner representation, and an estimability report.
- **H2:** corpus-free register instruction versus corpus-derived control, using a manually curated pre-existing organic or prospectively collected no-Pando corpus if the full importer is not built. Project-authored paired probes may supplement but are not the sole basis for a natural-history corpus claim.
- **H3:** same-intent paired exposure conditions with correct, absent, and deliberately wrong exposure control, plus a voice/genericness non-inferiority margin.

A decision to retire a founding hypothesis still requires an owner amendment under Part 0.

## 67. Phase -1 — No-Ingest Product and Register-Control Test

**Question:** Is explicit intent plus audience/register control useful before private-history infrastructure exists?

### 67.1 Phase -1A — protocol and probes

1. Start the operational cost ledger before protocol work and record research/protocol, implementation, owner setup, capsule/path review, and measurement overhead as they occur.
2. Select two or three materially different registers or venues.
3. Create approximately twenty to thirty innocuous paired intents balanced across several speech acts and exposures.
4. Partition them into induction, calibration, and untouched evaluation sets before inducing any control.
5. Freeze corpus-free register instructions from the owner’s verbal/context description, without using the reference texts as data.
6. The owner writes reference realizations without model assistance.
7. From the induction references only, propose capsules or anchors.
8. Apply a bounded keep/remove/reverse/adjust review.
9. Predeclare timing rules, voice floors, audience-fit floors, the minimum meaningful product improvement, Phase -1C eligibility and assignment rules, the observation horizon, and the minimum assigned-event count as numeric, dated values.

### 67.2 Phase -1B — walking-skeleton comparison

On untouched intents, compare four primary conditions:

1. generic same-model;
2. Pando core with approved intent and audience but no capsule;
3. Pando with correct control;
4. Pando with wrong control.

Auto-induced versus owner-reviewed control is tested on a balanced subset unless it is the primary decision.

Use equal candidate budgets and masked randomized presentation. The first owner judgment occurs before revealing the reference realization. Record whether the owner remembers its wording.

Measure:

- total active and wall-clock time;
- useful-draft coverage;
- audience and exposure fit;
- voice fidelity;
- semantic fidelity;
- preference and perceived ownership;
- setup cost;
- “would never say this here” and caricature events.

Include a small exploratory set of identical-content private-versus-public exposure probes. The confirmatory H3 test remains in Phase 2.

### Exit

Proceed with the product track if at least one low-burden correct-control condition passes Gates 1–3 and produces the predeclared utility improvement.

### Pivot or product stop

- auto controls work and review adds little → reduce review;
- controls fail but curated demonstrations work → carry demonstrations as a candidate;
- Pando core beats generic but manner control does not → narrow to explicit-intent/audience compilation while the hypothesis track continues;
- all product conditions fail → stop the drafting-product track.

A product stop does not adjudicate or cancel H1–H3.

### Artifacts

- paired-probe corpus;
- induction/calibration/evaluation split;
- baseline definitions;
- first register anchors and path;
- walking-skeleton UI;
- decision experiment and D7 evidence.

### 67.2.1 Phase -1P — Live-Content Preflight

**Question:** What minimum trust boundary must exist before a real message enters the routine core loop?

This is a narrow preflight, not the complete Phase 0 threat model and not authorization for private-history ingest. Before the first real Phase -1C event:

1. the no-send action regression passes;
2. the compute boundary for unredacted real message content is declared;
3. the working and temporary data locations are owner-controlled and documented;
4. content-rich telemetry, prompt logging, and remote crash reporting are disabled;
5. temporary-file creation and cleanup behavior is tested;
6. unredacted real event content remains on owner-controlled compute.

A remotely hosted generic baseline may be used for synthetic tasks and non-private project-authored probes under D9. It may not receive an unredacted real Phase -1C event. If no acceptable local generic baseline exists, the generic real-event comparison is deferred rather than routed through external compute; generic probe comparisons may continue.

### Exit

Every item above is recorded and passes before a real event is assigned to Pando or a generic assistant. Failure returns the product track to Phase -1B or defers real-event comparison; it does not cancel the founding-hypothesis package.

### Artifacts

- live-content preflight record;
- no-send and temporary-storage regression outputs;
- declared real-event compute boundary;
- generic-baseline locality decision.

### 67.3 Phase -1C — Routine Core Loop (minimum viable compiler)

**Question:** Does the smallest invariant-respecting compile loop beat unaided and generic drafting on the owner’s real routine messages?

Runs after Phase -1B and the live-content preflight (§67.2.1), before any Phase 0 private-history work. The core loop is deliberately minimal:

- the owner supplies intent and audience information through compact forms or natural-language fields; deterministic application code materializes provisional typed `IntentIR` and `AudienceIR` objects, and no model-based intent or audience inference is required;
- the owner is never required to hand-author YAML or an abstract syntax tree;
- deterministic `PolicyIR` over a tiny hand-curated subject set (on the order of ten subjects);
- one or two reviewed register anchors and one register path;
- single-candidate generation through a simple prompt assembler, in routine mode (§50.1);
- a minimal certificate: intent, audience, and policy digests plus deterministic verifier pass/fail;
- provisional Phase -1 records carry `schema_version: 0` and use one documented canonicalization method; Phase 0 ratifies or deliberately replaces both;
- a declared observation horizon, normally two to four weeks, together with a predeclared minimum assigned-event count.

Before condition selection, record every eligible low-stakes event. Assign events or days among unaided drafting, generic assistance, and Pando using a randomized schedule or simple predeclared rotation. Record skips, non-use, technical failures, and abstentions. Report both assigned-condition and used-condition results. Continue until both the declared observation horizon and minimum assigned-event count are complete.

The live-content preflight applies to every assisted condition. If no acceptable local generic baseline exists, defer the generic real-event arm rather than sending unredacted events to external compute; retain the generic condition for the non-private probe set.

Measure active and wall-clock time, useful-draft coverage, voice fidelity, audience fit, and the post-event choice “for the next similar message, would I choose this assigned workflow or write it unaided?” under the numeric thresholds predeclared in -1A. Continue the operational cost ledger; Phase -1C marks the beginning of its `routine_interaction` category, not the beginning of the ledger.

**Constraint:** no private-history ingest, retrieval, factorization, least-evidence, or discovery machinery may be built during -1C. The point is to falsify the product bet at the cheapest possible layer.

**Exit:** proceed to Phase 0 only after the observation horizon and minimum assigned-event count are complete, the core loop meets the predeclared benefit under assigned-condition analysis, and voice and fit floors are satisfied on routine events. Used-condition results explain mechanism but do not replace the assigned-condition decision. **Pivot:** the ladder in §67.2 applies unchanged; a -1C product stop does not adjudicate or cancel H1–H3 (§66.1).

**Artifacts:** the core-loop implementation (which becomes Stage 1 of §53), the Phase -1 assignment and non-use log, the live-content preflight record, the operational cost ledger through -1C, the provisional schema-v0 canonicalization note, and the D14 threshold record created in -1A—confirmed unchanged or amended through a dated pre-result entry.

## 68. Phase 0 — Trust Boundary, Setup, and Commitments

**Question:** What must be fixed before private data is explored?

### Required

- accept or amend this integrated specification;
- create and inspect all Pando data roots;
- record the lightweight threat model;
- record the natural-history compute boundary;
- confirm the action taxonomy and no-send capability test;
- ratify or deliberately replace the provisional Phase -1 `schema_version: 0` records and canonicalization method;
- define canonical serialization and digest versions;
- create initial schemas for the five IRs, generation events, and certificates;
- select the first candidate source;
- define early exclusions;
- define the episode-level holdout and guard-band procedure;
- write numeric, dated decision thresholds for Phase 1–3 before results are known.

### Exit

The repository contains:

- this specification;
- a decision log;
- a minimal configuration;
- the threat model;
- schema stubs and digest tests;
- a data-location diagnostic;
- an action-denial regression;
- the fixed experiment templates.

## 69. Phase 1 — Source and Corpus Viability

**Question:** Which source contains enough owner-authored, temporally useful, structurally recoverable evidence for H1, H2, and one practical vertical slice?

### Method

For each candidate source, score:

- owner-authored volume;
- time span and recency;
- reply and thread fidelity;
- addressee resolution;
- venue and exposure metadata;
- edits, deletions, reactions, mentions, and custom emotes;
- two-sided turn coverage;
- register coverage;
- stable native IDs;
- quote and attachment separability;
- origin and AI-assistance uncertainty;
- identity-compartment fit;
- import complexity.

For the selected source:

1. run source-native exclusion before normalization where possible;
2. normalize and apply the ID backstop;
3. construct identities, compartments, venues, duplicates, and episodes;
4. perform the contamination audit;
5. reserve development, calibration, guard band, and final lockbox;
6. freeze the immutable organic anchor;
7. define the current organic-window promotion procedure;
8. induce one analysis-only capsule without using it in live generation.

### Exit

At least one source supports:

- reliable owner/contact/quote separation;
- one useful register or venue;
- enough owner-authored evidence for the minimum H1/H2 package;
- a plausible audience profile;
- acceptable origin confidence;
- a coherent identity compartment.

A professional register is optional. Restricted-environment or hand-authored capsules remain valid fallbacks.

### Pivot

- one source viable → build one-source v1;
- no importer worth building, but a manual corpus is available → run the founding-hypothesis track without a product ingest stack;
- no usable corpus → H2 records a data-availability failure rather than silently becoming an untested claim.

### Artifacts

- source scorecards;
- bounded importer;
- normalized event store;
- identity and venue seed registries;
- contamination report;
- fixed partitions and anchor;
- D1 evidence.

## 70. Phase 2 — Audience/Policy Compiler and Direct H3 Test

**Question:** Can Pando represent exposure, enforce a small owner-defined policy, and causally reduce cross-context misfires without genericizing the output?

### 70.1 Deterministic compiler slice

For selected contexts:

1. implement manual `AudienceIR` capture;
2. implement platform comparison profiles;
3. support principal-set, venue-context, and exposure-class grants;
4. bind venue grants to profile fingerprints;
5. implement exceptions, denies, and three-valued coverage;
6. create a small manual style-marker and semantic-asset registry;
7. implement event-bound overrides and persistent policy changes;
8. implement identity compartments and at least one negative crossing test;
9. show compact audience and policy previews;
10. run monotonicity, incomparability, profile-change, and digest-invalidation properties.

Automatic discovery and Phenology are absent.

### 70.2 Direct H3 exposure experiment

For the same innocuous content and rhetorical target, construct paired contexts such as:

- private DM to a close friend versus public reply to the same friend;
- fixed private group versus searchable mutable venue;
- followers-only post versus open-web post.

Generate under:

1. no explicit exposure conditioning;
2. correct exposure conditioning;
3. deliberately narrower or private-biased exposure conditioning;
4. deliberately wider or public-biased exposure conditioning.

Keep intent, base model, candidate budget, register anchor, and presentation constant where possible.

Primary H3 outcome:

```text
lower cross-context misfire rate
AND
voice fidelity no worse than the predeclared margin
AND
omission harm no worse than the predeclared margin
```

Also measure protected-subject eligibility correctness, public/private carryover, genericness, coldness, and owner preference.

### Exit

- exposure states match the owner’s understanding;
- all deterministic grant and override invariants pass;
- H3 correct conditioning reduces misfires relative to absent and wrong conditioning;
- voice and relational obligations remain within margins;
- override burden is tolerable.

### Pivot

- detailed grant UI burdensome → expose coarse owner-facing classes while preserving the typed predicate internally;
- exposure control prevents disclosure but genericizes output → retain policy compilation and revise manner interactions; do not claim H3 success;
- manual context is accurate and fast → defer adapter work;
- no full product track → run the minimum H3 paired-probe implementation under §66.1.

### Artifacts

- audience compiler;
- profile comparator;
- policy reference monitor;
- override UI;
- H3 report;
- D10, D11, D15, and D22 evidence.

## 71. Phase 3 — H1 Measurement and Diagnostic Control

**Question:** Which context factors are measurably distinct, estimable, and useful enough to control generation?

### 71.1 Phase 3A — H1 manner measurement

On development evidence only:

- establish length, punctuation, capitalization, contraction, character n-gram, and other simple baselines;
- evaluate one candidate content-resistant style representation;
- mask markers, entities, quotations, and topic cues;
- fit main effects and sparse candidate interactions;
- use leave-one-factor-block-out comparisons;
- compare observational factors with content-controlled paired probes;
- test stability across future threads and time slices;
- produce the estimability report;
- report conditional rather than universal self bands.

The primary H1 claim requires evidence that at least two audience-conditioned registers are distinguishable after reasonable content controls. A null result is reported as instrument/data failure or lack of support, not silently relabeled.

### 71.2 Phase 3B — diagnostic control and dial

Use one frozen baseline generator and fixed selection policy to test:

- no manner control;
- correct capsule;
- wrong capsule;
- supported interaction versus additive-only baseline;
- several positions on one reviewed register path.

This stage asks whether measured differences can exert useful control. It does not select the final model family.

### Dyad activation

For candidate relationships, build learning curves using increasing prior evidence. A Sport activates only when it improves chronologically held-out or prospective product outcomes over parent venue and interaction factors by a meaningful margin.

### Exit

A factor, interaction, capsule, or path is retained only when it has:

- adequate support or an explicitly paired-probe basis;
- stable evidence;
- bounded owner review burden;
- downstream voice or audience-fit utility;
- no unacceptable semantic or policy cost.

### Pivot

- measurement weak, reviewed controls useful → use controls without claiming latent-factor recovery;
- measurement useful, generation control weak → retain diagnostic or reranking use only;
- interactions unsupported → retain additive baseline and explicit hand-reviewed overrides;
- dyad effects weak → use venue and exposure interactions only;
- simple stylometry matches complex representations → prefer the simple instrument.

### Artifacts

- H1 measurement report;
- estimability matrix;
- factor and interaction model;
- capsule/path inducer;
- dial test;
- dyad learning curves;
- D2, D4, and D8 evidence.

## 72. Phase 4 — Generation, H2, Selection, and Hardware

**Question:** Which corpus-derived control and local configuration produce recognizable voice and useful workflow at acceptable evidence, risk, and burden?

### 72.1 Stage A — model family and corpus-free baseline

Use paired probes and synthetic intent-conditioned tasks on existing or rented compute to compare candidate model families by:

- structured-intent fidelity;
- register-path responsiveness;
- candidate diversity;
- proposition-trace support;
- verifier compatibility;
- tokenizer behavior;
- context and KV-cache requirements;
- quantization degradation;
- latency and memory;
- license and local deployment support.

Define and freeze the best corpus-free register instruction before opening corpus-derived comparisons. It may use the owner’s explicit verbal description of the register and task context, but not owner-history text, owner reference realizations as examples, or a capsule induced from them.

### 72.2 Stage B — committed H2 evidence-value experiments

Stage B runs as part of the founding-hypothesis commitment even if the product track has narrowed. It may use a manually curated pre-existing organic or prospectively collected no-Pando owner corpus if the full ingest stack was not justified. Project-authored probes may supplement this corpus but do not by themselves establish the value of natural-history personalization. Any condition using natural-history text or a representation induced from it runs on owner-controlled hardware.

#### H2-A — corpus-derived control versus corpus-free instruction

Compare:

1. generic same-model;
2. Pando core with the frozen corpus-free register instruction;
3. Pando with a capsule or control induced from owner-authored corpus.

This directly tests whether the corpus adds voice value beyond register instruction alone. The comparison is balanced across at least two materially different registers or audiences whenever the available corpus permits.

Primary outcome:

```text
paired voice preference for corpus-derived control
subject to semantic and audience-fit non-inferiority
```

#### H2-B — raw evidence value beyond distilled control

Under the best corpus-derived capsule:

1. no raw examples;
2. distilled content-scrubbed demonstrations;
3. curated raw demonstrations;
4. minimal authorized retrieval;
5. broader retrieval, if still warranted.

This tests whether raw history adds value beyond a distilled corpus representation.

#### H2-C — corpus scope

Only after H2-A or H2-B shows value, compare:

- global owner evidence;
- venue evidence;
- relationship evidence where activated;
- current versus stale evidence;
- compartment-specific versus reviewed bridged evidence.

Do not bury the primary H2 contrast inside this exploratory scope comparison.

### 72.3 Stage C — candidate selection and control

Compare:

- one candidate;
- fixed multi-candidate generation;
- one draft plus localized alternatives;
- lexicographic reranking;
- optional prefix or steering;
- a single compact adapter only if simpler methods plateau.

Measure the full owner interaction, including time spent reading rejected candidates.

### 72.4 Stage D — local natural-history validation and hardware

Validate the finalist on owner-controlled hardware using development history and prospective tasks.

A major hardware purchase occurs only after:

- Stage A identifies a plausible model family;
- Stage B establishes the required corpus/voice value;
- the complete stack is benchmarked, including candidates, verifiers, embeddings, index, context, and peak memory;
- the configuration lies on the declared product/evidence frontier.

### Exit

Choose the smallest and simplest configuration that passes Gates 1–3 and offers the best utility/burden frontier.

### Pivot

- corpus-derived control fails H2-A → do not claim corpus value; retain corpus-free control if useful;
- distilled capsule matches raw history → remain capsule-first;
- raw evidence improves voice but violates semantic or regurgitation guardrails → reject it or reduce the evidence budget;
- least-evidence condition misses the voice floor → accept a larger evidence footprint only by measured decision;
- adapter adds little → do not maintain one;
- no local model meets thresholds → retain walking skeleton or defer hardware.

### Artifacts

- model shortlist;
- H2-A, H2-B, and H2-C reports;
- least-evidence frontier;
- selected candidate policy;
- full-stack benchmark;
- D3a, D3b, D7, D16, and D19 evidence.

## 73. Phase 5 — Optional Automation and Temporal Modeling

This phase begins only after the manual policy and capsule-based product demonstrate value.

### 73.1 Policy-subject discovery

Evaluate lexical-marker and semantic-asset candidate discovery for:

- review minutes per week;
- precision of useful candidates;
- missed known subjects;
- burst and dispersion filtering;
- avoidance of topic-only candidates.

Discovery never creates authorization.

### 73.2 Phenology

Use rolling-origin replay to estimate activation, dormancy, reactivation, and retirement for style markers. Compare simple decay with flexible models only when justified.

Phenology changes behavior and confidence, never grants or semantic-asset validity.

### 73.3 Generation-calibrated retrieval

Tune retrieval against downstream voice and audience-fit benefit after hard policy, compartment, and evidence-budget filters. Include semantic, regurgitation, latency, and maintenance penalties.

### 73.4 Compact personalization

Test prefix, steering, or adapter methods only when they materially:

- improve voice or product metrics;
- reduce routine raw-history use without missing voice floors;
- lower latency or context cost;
- simplify maintenance.

### 73.5 Anti-linkability research mode

Only after an owner decision defines compartments, a `linkability_evaluation` bridge, and acceptable voice cost, compare:

- compartment isolation alone;
- suppression of selected cross-compartment markers;
- dedicated compartment-specific manner controls;
- stronger obfuscation.

Report linkability reduction and voice loss together. This mode is never silently promoted into default generation.

### Exit

Each component is independently optional and must beat the manual baseline after review, risk, and maintenance costs.

### Pivot

If semantic blocking has poor recall or unacceptable false blocks, prefer positive offering of approved material plus post-generation warnings. Drop any claim of comprehensive non-disclosure.

## 74. Phase 6 — Counterbalanced Prospective Shadow Pilot

**Question:** Does Pando improve real communication enough to keep using after novelty and setup costs are counted?

### Method

Run draft-only use across at least two registers. Assign eligible events or days among:

- unaided drafting;
- generic assistant;
- Pando.

Use randomized or predeclared counterbalancing where feasible. Record every assigned event, including skips, failures, and abstentions.

Freeze:

- model and quantization;
- prompt/template version;
- candidate budget;
- selector;
- verifier policy;
- evidence budget;
- capsule and register-path versions;
- timing instrumentation.

Measure:

- active and wall-clock task time;
- useful-draft coverage;
- audience, venue, and exposure fit;
- voice fidelity;
- omission harm;
- semantic fidelity;
- warnings, blocks, overrides, and abstentions;
- independently labeled risk opportunities;
- compartment behavior;
- owner preference and perceived ownership;
- the post-event future-workflow choice: “for the next similar message, would I choose this assigned workflow or write it unaided?”;
- skip and non-use reasons;
- maintenance burden;
- latency and reliability.

Report:

1. assigned-condition results;
2. used-condition results;
3. adoption and skip behavior;
4. order and carryover diagnostics.

### Severe incident rule

A severe unexpected disclosure, compartment crossing, unsupported high-stakes claim, invalid override acceptance, or communication-action capability halts the affected pilot path.

Resumption requires:

- plausible root cause;
- a regression case;
- remediation;
- rerunning the affected qualification suites;
- an owner decision that the remaining class of risk is acceptable.

### Exit → continue

- Gates 1–3 pass;
- the primary workflow metric improves by the prewritten meaningful amount;
- useful-draft coverage is high enough to matter;
- maintenance and failure-recovery burden do not erase value;
- the owner voluntarily continues after the declared novelty horizon;
- any least-evidence deployment still meets the voice floor.

### Exit → narrow or stop

- the total task is not easier;
- generic assistance performs equivalently on voice and utility;
- maintenance dominates savings;
- the system routinely abstains or returns generic social failures;
- recurrent policy, semantic, compartment, or public/private carryover failures remain unresolved;
- anti-linkability cost exceeds the owner’s declared budget.

### Artifacts

- intention-to-treat pilot report;
- used-condition mechanism report;
- final decision record;
- production regression suite;
- prioritized v2 backlog or stop rationale.

## 75. Timeline Honesty

No fixed weekend estimate is normative.

Distinguish:

- **founding-hypothesis package:** answers H1–H3 with minimal manual tooling;
- **research prototype:** demonstrates one mechanism;
- **walking skeleton:** supports the no-ingest compiler interaction;
- **private-history ingest alpha:** analyzes one source without influencing live drafts;
- **policy/compiler beta:** enforces the trusted boundaries;
- **durable personal v1:** reliable enough for continuing use;
- **commercial or shared product:** outside this specification.


# Part XIII — Decision Log

## 76. Current Decisions

Rows are append-only: a decision is superseded by a new row, never by editing history. Every new row records a date and any decision it supersedes. Legacy rows that predate this requirement are marked `legacy`; their historical dates remain in version control rather than being invented here.

| ID | Date | Supersedes | Decision | Status | Evidence / next phase | Reversibility note |
|---|---|---|---|---|---|---|
| D1 | legacy | — | Initial source and importer | Open | Phase 1 source scorecards | Add sources only after one works |
| D2 | legacy | — | Manner measurement instrument | Open | Phase 3A | May remain diagnostic only |
| D3a | legacy | — | Model-family shortlist | Open | Phase 4A | Highly reversible |
| D3b | legacy | — | Final local configuration and hardware | Open | Phase 4D | Avoid purchase before full-stack evidence |
| D4 | legacy | — | Relationship/Sport activation | Open | Phase 3 learning curves | Default is no dyad factor |
| D5a | legacy | — | V1 policy-subject model | **Decided** | Style markers and semantic assets; manual registry; exact/normalized checks; best-effort semantic warnings | Discovery may remain minimal |
| D5b | legacy | — | Automatic discovery and Phenology | Open / optional | Phase 5 | Must beat manual baseline |
| D6 | legacy | — | Personal-use data posture | **Decided** | Broad local retention within compartments; owner-managed source data and backups | Reopen if use basis changes |
| D7 | legacy | — | Manner-control posture | **Partly decided** | Capsule-first, structured review, local register paths | Exact controls remain empirical |
| D8 | legacy | — | Manner model structure | **Decided for representation** | Main effects plus sparse supported interactions; estimability report | Estimator may change without re-ingest |
| D9 | legacy | — | Rented-compute corpus policy | **Decided** | Synthetic tasks and project-authored paired probes only | Reopen only deliberately |
| D10 | legacy | — | Audience model | **Decided** | Rhetorical audience + venue + native exposure with field provenance | Platform profiles remain to implement |
| D11 | legacy | — | Authorization and override | **Decided** | Full-envelope grants; event-bound override; persistent policy changes | No-send remains absolute |
| D12 | legacy | — | High-risk generation defaults | **Decided** | Owner override leads to restricted `realize_only`; non-owner impersonation unsupported | Category set may be revised |
| D13 | legacy | — | Canonical voice and feedback | **Decided** | Immutable organic anchor + reviewed current organic window + separate feedback stream | Promotion rules may tighten |
| D14 | legacy | — | Product success thresholds | Open by design | Written before each decision experiment | Post-hoc changes require dated note |
| D15 | legacy | — | Platform-specific exposure semantics | Open | Phase 2 profiles | Version as platforms change |
| D16 | legacy | — | Routine raw-exemplar use | Open | Phase 4 H2-B and evidence frontier | Default remains no raw retrieval |
| D17 | legacy | — | Intent anchor and voice-primary revision | **Decided** | Part 0 and INV-00 | Part 0 changes are owner-only |
| D18 | legacy | — | Identity compartments and anti-linkability | **Partly decided** | Compartment isolation is default; anti-linkability is optional and explicitly trades against INV-00 | Enable only per dated owner decision |
| D19 | legacy | — | Least-evidence personalization | Open / experimental | Minimize evidence subject to voice, fit, semantic, and coverage floors | A larger footprint is allowed if measured value justifies it |
| D20 | legacy | — | Typed communication compiler | **Decided** | Typed IRs; small reference monitor; models as untrusted realizers | Model implementations remain replaceable |
| D21 | legacy | — | Non-semantic personalization and proof-carrying drafts | **Decided** | INV-11, proposition provenance, generation event, draft certificate | Detector choices remain empirical |
| D22 | legacy | — | Exposure order and grant predicate | **Decided** | Product partial order; three-valued coverage; profile-bound grants | UI may simplify, semantics may not |
| D23 | legacy | — | Action taxonomy and trusted authority boundary | **Decided** | No send/post/react/forward/schedule; manual/read-only context | Composer insertion deferred |
| D24 | legacy | — | Staged implementation | **Decided** | Walking skeleton → ingest alpha → policy/compiler beta → durable v1 | A stage may stop without invalidating hypothesis work |
| D25 | 2026-07-24 | — | External-review triage (v5.1) | **Decided** | Adopted: Phase -1C, routine mode, verifier graduation rule, cost ledger, forced choice, Tropism closure, numeric thresholds. Icebox pending Phase 1 evidence: capability-scoped realization, exposure-lattice formalization, shareable redacted certificates, registry bulk-import workflow. Declined: removing botanical naming. Already present in v5: content-scrubbed demonstrations, compartment-scoped steering, certificate traces, hypothesis insulation | Icebox items revisit with evidence, not by default |
| D26 | 2026-07-24 | D25 (operational portions only) | v5.1.1 experiment-validity and qualification cleanup | **Decided** | Supplements D25 with the live-content preflight, prospective Phase -1C assignment and minimum count, scoped routine defaults and escalation, held-out verifier qualification, Phase -1A cost accounting, provisional schema-v0 capture, and the future-workflow field | Operational details may be refined before decision data are observed; post-result changes require a dated new row |

## 77. Current Implementation Authority and Remaining Owner Decisions

This specification is sufficiently specified to:

- write the Phase -1 protocol;
- implement the walking skeleton and the narrow live-content preflight;
- define the core IR schemas and digests;
- build the no-send action boundary;
- draft the Phase 0 threat model;
- score candidate sources.

The following remain intentionally owner-dependent and cannot be silently decided by implementation:

- exact predeclared success thresholds;
- which owner identities belong in which compartments;
- any compartment bridge;
- whether and where anti-linkability is enabled;
- the acceptable measured voice cost of anti-linkability;
- which sources and conversations are excluded;
- any one-time override or standing policy change;
- whether a restricted environment permits capsule induction or egress;
- whether a hardware purchase is justified by Phase 4 evidence.

The remaining technical questions are experimental rather than missing policy.


# Part XIV — Implementation Gates and Checklists

## 78. Before Phase -1

- [ ] Start the operational cost ledger before protocol or implementation work.
- [ ] Select two or three registers, venues, or compatible register anchors.
- [ ] Separate induction, calibration, and untouched evaluation intents.
- [ ] Define generic, Pando-core, correct-control, and wrong-control conditions.
- [ ] Write voice and audience-fit floors.
- [ ] Write the minimum meaningful utility improvement.
- [ ] Freeze candidate budget and presentation format.
- [ ] Define active-time instrumentation.
- [ ] Define Phase -1C event eligibility, assignment or rotation, observation horizon, and minimum assigned-event count.
- [ ] Define the provisional `schema_version: 0` records and canonicalization method.
- [ ] Define reference-memory and duplicate-judgment controls.
- [ ] Create at least one local register path and dial test.
- [ ] Record that a product stop does not cancel the H1–H3 package.

### 78.1 Before the First Real Phase -1C Event

- [ ] The no-send action regression passes.
- [ ] The real-event compute boundary is declared.
- [ ] Working and temporary data locations are owner-controlled and documented.
- [ ] Content-rich telemetry, prompt logging, and remote crash reporting are disabled.
- [ ] Temporary-file creation and cleanup behavior are tested.
- [ ] Unredacted real content remains on owner-controlled compute.
- [ ] The generic real-event baseline is local, or that arm is explicitly deferred.
- [ ] Every eligible event will be recorded before condition selection.

## 79. Before Private Ingest

- [ ] Accept this specification as the current source of truth.
- [ ] Create and inspect all Pando data roots.
- [ ] Confirm private-history locality and network boundaries.
- [ ] Write the lightweight threat model.
- [ ] Disable content-rich telemetry and remote crash reporting.
- [ ] Bind any local web UI to loopback with origin/CSRF protection.
- [ ] Pin dependencies and set parser resource limits.
- [ ] Define source-native exclusions and the normalized-ID backstop.
- [ ] Select the first source and identity compartment.
- [ ] Implement owner/contact/quote separation.
- [ ] Define duplicate, episode, guard-band, and lockbox rules.
- [ ] Define contamination-audit fields.
- [ ] Define the immutable organic anchor and current organic window.
- [ ] Verify the data-location diagnostic.

## 80. Before Private-History Generation

- [ ] `IntentIR`, `AudienceIR`, `PolicyIR`, `MannerIR`, and `DraftIR` validate.
- [ ] Canonical serialization and digest regression tests pass.
- [ ] Manual event-time context capture exists.
- [ ] Exposure comparison and three-valued coverage pass property tests.
- [ ] Venue grants bind to profile fingerprints.
- [ ] Principal, venue, and exposure grants plus exceptions are implemented.
- [ ] Event overrides invalidate on every bound-state change.
- [ ] Persistent policy changes display a scope diff.
- [ ] Identity compartments and directional bridges are enforced.
- [ ] INV-11 proposition provenance is enforced.
- [ ] Requested and unexpected protected-subject flows differ.
- [ ] `realize_only` restrictions pass.
- [ ] Received, quoted, deleted, retracted, and uncertain-origin text cannot enter the owner-exemplar pool.
- [ ] Evidence budgets and holdout boundaries are enforced.
- [ ] Every owner-visible private-history candidate receives a valid certificate.
- [ ] Protected-subject and regurgitation checks run on every candidate.
- [ ] The lexicographic selector has a voice floor.
- [ ] No communication action is available.
- [ ] Clipboard and export behavior match the action taxonomy.
- [ ] Minimum local security controls in §25 are verified.

## 81. Before Pilot

- [ ] Eligible-event rules are predeclared.
- [ ] Independent risk-opportunity labels are defined.
- [ ] Assigned-condition and used-condition analyses are planned.
- [ ] Generic and unaided comparison conditions are frozen.
- [ ] Model, prompt, quantization, capsules, register paths, evidence budget, candidate budget, selector, and verifier policy are versioned.
- [ ] Voice and audience-fit non-inferiority margins are dated.
- [ ] Active and wall-clock timing rules are frozen.
- [ ] Minimum event and opportunity counts are stated.
- [ ] Final historical holdout remains unopened until its designated analysis.
- [ ] Every statistical hard gate has a scoped, versioned qualification record based on a frozen qualification set or prospective canaries not used for tuning.
- [ ] Severe-incident halt and requalification procedure is written.
- [ ] Maintenance and failure-recovery time are recorded.
- [ ] Anti-linkability is disabled unless an explicit decision and voice-cost budget exist.
- [ ] The novelty/adoption horizon is declared.


# Part XV — Working Bibliography and Research Position

## 82. Bibliography Status

This is a working engineering bibliography, not a publication-ready reference list. Entries inherited from earlier drafts or added during architectural review that require exact citation, title, date, or claim verification remain marked accordingly.

The bibliography has two roles:

1. identify ideas that shape v1 design;
2. prevent Pando from claiming novelty merely because several literatures were not considered together.

Exact bibliographic verification is not a blocker for the personal prototype, but it is required before public novelty, security, or empirical-performance claims.

## 83. Linguistic and Sociological Foundations

### Audience design, imagined audiences, and context collapse

- Bell (1984), “Language style as audience design.” Foundational for distinguishing addressee, auditor, overhearer, and broader audience design.
- Bell (2001), “Back in style: Reworking audience design.”
- Clark and Murphy (1982), original audience-design formulation. **[VERIFY exact citation]**
- Giles, Communication Accommodation Theory. **[EXPAND canonical references]**
- Rickford and McNair-Knox (1994), addressee- and topic-influenced style shift.
- Goffman (1959), *The Presentation of Self in Everyday Life*. Audience segregation and embarrassment under merged contexts.
- Marwick and boyd (2011), “I tweet honestly, I tweet passionately.” Imagined audiences and context collapse.
- Litt (2012); Litt and Hargittai (2016), imagined-audience modeling. **[EXPAND]**

### Community-indexed language and social meaning

- Eckert and McConnell-Ginet (1992), communities of practice. **[VERIFY exact citation]**
- Eckert (2008), variation and the indexical field.
- Agha (2003), enregisterment and the social life of cultural value. **[EXPAND]**
- Coupland (2007), *Style: Language Variation and Identity*.
- Gumperz (1982), *Discourse Strategies*, contextualization cues and code-switching.
- Danescu-Niculescu-Mizil et al. (2013), community-member lifecycle and changing language use.
- Nguyen and Rosé (2011), forum-specific jargon among veteran members.

### Dyadic co-construction and interaction

- Brennan and Clark (1996), conceptual pacts and partner-specific lexical choice.
- Clark and Wilkes-Gibbs (1986), collaborative reference.
- Pickering and Garrod (2004), interactive alignment. **[EXPAND]**
- Danescu-Niculescu-Mizil et al., “Echoes of Power.” **[VERIFY exact citation]**
- Ireland and Pennebaker, linguistic style matching. **[EXPAND]**
- Sacks and Schegloff, recipient design and sequence organization. **[EXPAND canonical references]**
- Brown and Levinson; Spencer-Oatey, politeness, facework, and rapport management.

### Register, privacy, and paralanguage

- Biber (1988), multidimensional register analysis. **[EXPAND]**
- Halliday, field/tenor/mode. **[EXPAND canonical reference]**
- Nissenbaum (2010), *Privacy in Context*. Contextual integrity as a foundation for context-bound information flow.
- Petronio, Communication Privacy Management. Boundary coordination and co-owned private information.
- Emoji, reaction, and custom-emote sociolinguistics. **[ADD two or three anchor papers before public write-up]**

### Authorship privacy, pseudonymity, and linkability

- Authorship attribution and cross-domain attribution literature is directly relevant to the risk that distinctive owner voice links separate identities. **[ADD anchor surveys and current benchmark papers before anti-linkability claims]**
- Authorship obfuscation and privacy-preserving text rewriting literature is relevant to the optional `attenuate_linkability` objective. **[VERIFY methods and utility tradeoffs before implementation claims]**
- Pando treats linkability reduction as an owner-selected objective with measured voice cost, not as a universal definition of safer writing.

## 84. NLP Foundations

### Style measurement

- Patel et al., LISA / StyleGenome. Interpretable style dimensions; residual content and annotation caveats.
- Patel et al., StyleDistance. Content-independent style measurement through hard pairs.
- Rivera-Soto et al. (2021), LUAR authorship representations.
- Wegmann and Nguyen (2021); Wegmann et al. (2022), STEL, STEL-or-Content, and CISR.
- Stylometric baselines remain mandatory; a complex representation must outperform simple length, punctuation, and character-level features to earn use.

### Style and register control

- TinyStyler (Findings EMNLP 2024), a bridge from authorship representations to efficient style transfer.
- Jin et al. (2022); Hu et al. (2022), text-style-transfer surveys. **[VERIFY exact references]**
- Rao and Tetreault (2018), GYAFC formality transfer.
- Controllable Text Generation for LLMs: A Survey. **[VERIFY publication details]**
- LM-Steer, Style Vectors, in-context vectors, and contrastive activation steering. **[PIN exact references before implementation claims]**

### Personalization and retrieval

- LaMP and LongLaMP, history-conditioned personalization benchmarks.
- Pearl (CustomNLP4U 2024), retrieval optimized for downstream generation benefit rather than similarity alone.
- OPPU, one parameter-efficient module per user.
- PER-PCS, shared decomposed adapter pieces.
- Profile-to-PEFT, profile-to-adapter generation. Population-trained assumptions are not automatically transferable to one owner’s relationship edges.
- TAP-PER, compact temporal prefix personalization. Treat it as relevant to temporal personalization; verify exact state-size, adaptation, and transfer claims before citation.
- *Personalization of LLMs: A Survey*. **[VERIFY final citation]**

### Entrainment and addressee-aware generation

- LEEETs-Dial (Findings NAACL 2024), lexical-entrainment-aware generation.
- “A Listener’s Social Identity Matters” (INLG 2020), listener identity in response generation.
- Persona-aware multi-party response generation (LREC-COLING 2024), speaker and addressee conditioning.
- “Catch Me If You Can? Not Yet” (Findings EMNLP 2025), difficulty of informal personal-style reproduction and the value of complementary metrics.

### Prompt/data separation, provenance, and agent boundaries

- StruQ, structured separation of instructions and untrusted data. **[VERIFY exact publication details before citation]**
- CaMeL, capability-oriented control and data-flow enforcement around an untrusted language model. **[VERIFY exact publication details before citation]**
- Work on prompt injection, retrieval poisoning, and tool-capability isolation should inform the reference monitor and regression suite. **[REFRESH from primary sources at implementation time]**
- Pando's typed IRs and proposition provenance are engineering responses to this problem class; they are not claimed to eliminate semantic prompt injection.

### Computational sociolinguistics

- Nguyen et al. (2016), computational sociolinguistics survey.

### ML systems engineering

- Sculley et al. (2015), “Hidden Technical Debt in Machine Learning Systems,” NeurIPS. The modeling code is the small box; data dependencies, configuration, serving, and boundary erosion dominate system cost. Directly anticipates Pando’s cost shape: importers, platform adapters, identity resolution, and venue-profile maintenance are the standing burden, while the modeling risk is front-loaded into cheap experiments and then retired.

## 85. Security and Trusted-Core References

V1 now requires a modest security posture rather than deferring all hardening. Implementation should consult current primary or authoritative sources on:

- prompt injection and untrusted retrieved content;
- structured prompt/data separation;
- capability systems and reference monitors;
- vector, embedding, and local-index access control;
- software and model supply chains;
- localhost web UI protections;
- archive parser and decompression safety;
- logging, crash reporting, temporary files, clipboard synchronization, and backup leakage;
- privacy-aware deletion from learned representations for any later stronger deletion claim.

Security guidance changes. Exact implementation recommendations are refreshed when Phase 0 begins and before any public security claim.

## 86. Reading Priority

### Priority 1 — directly shapes v1

- Bell (1984)
- Brennan and Clark (1996)
- Nissenbaum (selected chapters or strong summaries)
- TinyStyler
- PEARL
- StyleDistance and simple stylometric baselines
- Catch Me If You Can? Not Yet
- StruQ and CaMeL, after citation verification
- current authoritative localhost, parser, and dependency-hardening guidance

### Priority 2 — shapes factor, interaction, and identity design

- LEEETs-Dial
- listener-identity and multi-party addressee work
- Danescu-Niculescu-Mizil et al. on community lifecycle and coordination
- Eckert (2008)
- Gumperz (1982)
- Biber (1988)
- authorship attribution and obfuscation surveys
- pseudonymity and context-collapse research

### Priority 3 — optional advanced control

- OPPU, PER-PCS, Profile-to-PEFT, TAP-PER
- activation steering and prefix methods
- advanced temporal-state models
- semantic protected-information detection
- generation-calibrated retrieval
- anti-linkability transformations

## 87. Tentative Novelty Position

Broad claims such as “nobody conditions on the interlocutor,” “style transfer is unstudied,” or “typed prompting eliminates prompt injection” are rejected.

A narrower candidate contribution, pending systematic search, is:

> **A single-owner typed communication compiler that transforms explicit communicative intent, event-specific audience exposure, owner-defined authorization, identity-compartment constraints, and audience-conditioned register controls into proof-carrying drafts, while treating language models as untrusted realization engines.**

A second empirical contribution may be:

> **A constrained personalization frontier that asks for the least invasive evidence representation meeting voice, semantic, audience-fit, and useful-coverage floors, together with an optional measured anti-linkability trade across owner-defined identity compartments.**

The likely novelty is the architecture and evaluation of the composition:

- typed meaning, audience, policy, and manner IRs;
- deterministic full-envelope authorization;
- proposition-level non-semantic personalization;
- context-constrained register paths;
- compartment-scoped evidence and adaptation;
- proof-carrying drafts;
- prospective whole-workflow evaluation.

No one component is presumed novel in isolation.

---

# Part XVI — Migration from the Earlier Documents

## 88. Canonical-Document Rule

Once the owner accepts this specification:

- this file becomes the normative source of truth;
- v5.1 and all earlier specifications remain historical design records;
- Part 0 remains owner-amendable only;
- implementation changes begin with IR, invariant, experiment, or decision-log updates here;
- generated schemas and tests reference stable decision IDs and schema versions rather than fragile prose alone.

## 89. Supersession Rule

The cumulative v2→v5 replacement tables were removed in v5.1 as historical mass; the full lineage lives in version control and in the revision changelogs (§0.1–§0.5). The binding statement is one sentence: **this document supersedes all earlier formulations wherever they differ.**

## 90. Accepted Product Defaults

The current accepted defaults are:

- personal, local, single-owner use;
- one human owner may have multiple registered owner identities;
- identity compartments block evidence flow by default;
- anti-linkability is off unless explicitly enabled;
- no autosend or communication tools;
- explicit owner-approved intent;
- typed `IntentIR`, `AudienceIR`, `PolicyIR`, `MannerIR`, and `DraftIR`;
- models are untrusted realization, retrieval, interpretation, and scoring components;
- deterministic exposure, grant, override, compartment, and action boundaries;
- incoming and quoted text are never owner voice;
- personalization cannot add substantive meaning;
- audience exposure envelopes rather than fictional exact audiences;
- principal, venue, and exposure-class grants over the full envelope;
- event-bound overrides separate from standing policy changes;
- style markers and semantic assets as distinct policy-subject types;
- manual/best-effort semantic detection in v1;
- capsule-first register control with local dial paths;
- sparse interactions only when supported;
- least-evidence personalization subject to mandatory voice and product floors;
- raw exemplars only after H2-B evidence;
- immutable and current organic voice references;
- proof-carrying private-history drafts;
- whole-workflow, intention-to-treat, and prospective evaluation;
- staged implementation and evidence-gated hardware.

## 91. Remaining Open Questions

The remaining questions are experimental or event-specific:

1. Which two or three registers and one register path should Phase -1 use?
2. Which source is the best first importer?
3. Which owner identities require separate compartments?
4. Does the owner want anti-linkability for any compartment pair, and at what voice-cost budget?
5. How much capsule review is worth doing?
6. Which manner representation survives content controls?
7. Which sparse interactions are estimable?
8. Does corpus-derived control beat the frozen corpus-free instruction?
9. Does raw evidence add enough value beyond the capsule?
10. What evidence budget reaches the voice floor?
11. Which local model and candidate policy pass the gates?
12. What exact success threshold should be written before each decision experiment?

These questions do not authorize silent implementation choices. Their answers enter the decision log.

## 92. Immediate Next Artifact

The next artifact should be a **Phase -1 Protocol and Core Schema Skeleton** containing:

- selected registers, venues, and one compatible register path;
- balanced paired-intent template;
- induction, calibration, and evaluation split;
- capsule/anchor induction and bounded review procedure;
- four primary generation conditions;
- timing, audience-fit, voice-fidelity, and reference-memory forms;
- prewritten gate thresholds;
- schema stubs for the five IRs, canonical digest rules, and generation-event record;
- a no-send action regression and live-content preflight checklist;
- a routine-mode interaction sketch with identity/compartment-scoped defaults (§50.1);
- Phase -1C eligibility, assignment or rotation, observation horizon, and minimum event count;
- provisional `schema_version: 0` IR and canonicalization rules;
- an operational cost ledger template with the §3.1 categories;
- a statistical-verifier qualification record and held-out-canary protocol;
- the minimum founding-hypothesis fallback package.

This artifact can be drafted without reopening Part 0 or the architectural decisions settled in this specification.

---

# Appendix A — Compact Configuration Sketch

```yaml
project:
  use_basis: personal_local
  architecture: typed_communication_compiler
  autosend: false
  natural_history_third_party_compute: false

identity:
  owner_identities: []
  compartments:
    default_crossing: prohibited
  anti_linkability:
    enabled: false
    requires_owner_decision: true

trust:
  statistical_models_create_authority: false
  private_history_network_egress: false
  real_event_content_owner_controlled_compute: true
  local_ui_loopback_only: true
  content_rich_telemetry: false
  statistical_hard_gate_qualification: held_out_required

policy:
  grant_types:
    - principal_set
    - venue_context
    - exposure_class
  coverage_logic: three_valued
  venue_profile_binding: true
  event_overrides:
    digest_bound: true
  persistent_policy_changes:
    separate_type: true

personalization:
  non_semantic: true
  default: capsule_first
  register_paths: true
  raw_exemplars: experiment_only
  least_evidence:
    objective: constrained
    mandatory_floors:
      - voice_fidelity
      - audience_fit
      - semantic_fidelity
      - useful_draft_coverage
  relationship_factor: disabled_until_evidence
  post_pando_adaptation: separate_stream

evaluation:
  primary:
    - total_active_task_time
    - useful_draft_coverage
    - audience_venue_fit
    - voice_fidelity
    - semantic_fidelity
    - policy_and_compartment_performance
    - owner_preference
    - maintenance_burden
  preferred_tasks: prospective_intents
  assigned_condition_analysis: true
  fixed_historical_lockbox: true
```

# Appendix B — Compact Compilation Decision Flow

```text
1. Which registered owner identity and identity compartment apply?
2. What does the owner intend to communicate?
3. Which thread claims, if any, has the owner confirmed?
4. Who is the rhetorical target?
5. What venue and native exposure rules apply, and how were they observed?
6. Does the approved intent request a policy subject outside standing grants?
      yes → remove / allow once for this exact event / change standing policy
7. Which manner anchors, interactions, and register path are supported?
8. What is the lowest evidence level predicted to meet the voice floor?
9. Build a proposition-sourced Cambium plan.
10. Generate a fixed candidate budget with no communication tools.
11. Verify semantics, provenance, policy subjects, regurgitation,
    register, exposure, and compartment integrity.
12. Apply lexicographic selection and voice/audience floors.
13. Present a proof-carrying draft, warning, override request, or abstention.
14. Owner edits and sends outside Pando.
15. Record outcome without treating “sent” as automatic style approval.
```

# Appendix C — One-Sentence Project Test

The canonical copy lives in Part 0 (§0B) and is owner-amendable only. Reproduced for convenience:

> **Pando is worth building if, with a tolerable amount of setup and maintenance, explicit intent plus audience-aware register control makes the owner's real communication measurably easier and more context-appropriate than both unaided drafting and a generic assistant, in drafts the owner recognizes as their own voice — without Pando autonomously widening disclosure or taking communication actions. A Pando that drafts appropriately but sounds like anyone is a partial failure, even if every efficiency metric passes.**

# Appendix D — Compiler Trust Summary

```text
Owner decides:
  intent, identity, compartment, policy, overrides, bridges, sending

Trusted compiler decides:
  schema validity, digest binding, exposure comparison, grant coverage,
  override validity, evidence budgets, proposition-source admissibility,
  compartment flow, certificate binding, action denial

Statistical components propose:
  thread interpretation, capsule hypotheses, retrieval candidates,
  generated language, semantic matches, voice and audience-fit scores

No statistical proposal becomes authority without the trusted compiler
or an explicit owner interaction.
```

# Appendix E — V5.1.1 Revision Fidelity Check

The v5.1 fidelity check is superseded and retained in version control.

## E.1 Does Part 0 still describe the document that follows it?

**Yes.** Part 0 remains byte-for-byte unchanged from v4. V5.1.1 adds no communication, data-access, authorization, identity-flow, or personalization capability. It tightens when real message content may enter Phase -1C, how routine events are assigned and analyzed, how convenience defaults are scoped, and how statistical hard gates qualify. Those changes serve the existing North Star rather than replacing it.

## E.2 Is every founding hypothesis still covered by a committed experiment?

**Yes.** H1 remains committed in Phase 3A, H2 in Phase 4B, and H3 in the direct Phase 2 experiment plus Phase 6. Section 66.1 continues to insulate the minimum H1–H3 package from every product stop, including failure of the live-content preflight or Phase -1C product gate.

## E.3 Does v5.1.1 trade against INV-00?

**No new trade.** Prospective assignment, complete cost accounting, scoped routine defaults, and held-out verifier qualification make the voice and utility claims more credible without lowering the voice floor. The live-content preflight adds a small amount of setup before real use, but it does not substitute generic output or relax recognizable-owner-voice requirements. The two standing explicit trades remain unchanged: least-evidence personalization and optional anti-linkability.
