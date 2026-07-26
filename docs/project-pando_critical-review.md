# Project Pando — Critical Review of the Integrated Specification

> **Status:** review of spec v5.1.1, conducted 2026-07-26
> **Role:** external critical read of the project plan, requested by the owner. Not a revision proposal. Per the review posture recommended below, this document should trigger *subtraction and re-sequencing*, not a v5.2.
> **Scope:** three questions. (1) Has the specification become the product? (2) Which unknowns does the plan hand-wave? (3) Was the choice of LLMs as the realization engine validated, or anchored?

---

## 1. Verdict: the spec has become the product

The specification exhibits the failure mode the owner suspected. Five major revisions (v3 → v4 → v5 → v5.1 → v5.1.1), a 26-entry decision log, changelogs with mandatory "Removed" subsections, an amendment protocol, and a review-fidelity ritual that binds all future reviews — against zero lines of code, zero export files opened, and zero blind voice judgments made.

Evidence from the document itself:

- **§92, "Immediate Next Artifact," is another document** — a 14-section protocol skeleton. After 4,500 lines, the plan's output is more plan.
- **The D25/D26 loop is a runaway process.** The spec now grows primarily by metabolizing LLM reviews of itself. Each cycle adds validity machinery (preflights, qualification records, prospective-assignment rules) that is individually defensible and collectively a governance system for a codebase that does not exist. The loop has no termination condition because every addition is plausible.
- **The spec escaped its own accounting.** §3.1 mandates an operational cost ledger "beginning before protocol work in Phase -1A" — which means the largest cost incurred to date, the spec itself, is unrecorded. The first honest ledger entry should be a retroactive estimate of spec-authoring hours under `research_protocol`.
- **§0.6's own words describe what happened despite the rule:** "reviews add by default; subtraction is an assigned duty."

To be fair: the bones are good. Cheapest-first sequencing, wrong-control conditions, assigned-vs-used analysis, the manner/membership distinction, statistics-never-create-permission — these are durable. The problem is not the ideas; it is that specification mass substituted for the cheap empirical contact the spec itself advocates.

## 2. Unknowns the plan hand-waves

Ranked roughly by (probability the assumption is false × cheapness of finding out).

### 2.1 Can the owner's history actually be exported usably?

H2, the compartment model, evidence budgets, holdout partitioning, contamination audits, and Tropism all assume a corpus with addressee resolution, thread structure, reply fidelity, and venue metadata. Real platform exports are notoriously lossy in exactly these fields (e.g., Discord's data package returns the owner's messages without surrounding conversation, gutting two-sided turn pairs and addressee inference). The spec scores this in Phase 1 with a 13-criterion rubric — but no export file has been opened. This is an afternoon of work with zero code that could invalidate a large fraction of the data-model architecture.

### 2.2 Can the owner recognize their own voice blind?

The entire evaluation edifice — voice floors, lexicographic selection, Gate 3 — rests on the owner making masked, calibrated, test-retest-reliable judgments of their own register. §3.3 designs sophisticated *controls* for this measurement; the prior question — is owner self-recognition above chance against a competent generic model doing register imitation? — is never tested cheaply. The spec's own bibliography ("Catch Me If You Can? Not Yet") warns that informal personal style is where imitation detection is hardest. If recognition is near chance, the primary metric collapses. This is a weekend with no infrastructure: ~20 blind trials, held-out real messages vs. model imitations.

An unfixable residual should also be named: the owner wrote the spec and will recognize experimental conditions by texture, not just content. The §58.5 demand-effect controls mitigate; they cannot eliminate.

### 2.3 Does numeric manner control actually control anything?

MannerIR resolves ~17 dimension floats with uncertainties; register paths interpolate between anchors with monotonicity tests; Tropism applies bounded adjustments. All of this presumes that "warmth +0.3, hedging −0.2" fed through a "simple prompt assembler" produces monotone, stable movement in model output. Fine-grained scalar style steering of LLMs via prompting is an open research problem with mostly negative results at this granularity. The spec builds interpolation algebra and sparse interaction terms on top of a control primitive that has never been observed to work. A day of prompt experiments would establish whether the realistic control surface is 17 continuous dimensions or 3 coarse ones — a finding that would delete a large fraction of Part VIII.

### 2.4 Is structured intent entry faster than just typing the message?

The primary metric is total active task time, and Phase -1C targets *routine low-stakes messages* — precisely the class where drafting cost is near zero and intent-articulation overhead dominates. There is an unacknowledged tension: the product is most plausible for high-effort messages, but the validation plan (correctly avoiding risk) tests it where the value proposition is weakest. If -1C fails, it will be unclear whether the concept failed or the venue was rigged against it. A paper prototype — timing intent-plus-audience entry vs. just writing, for ~20 real messages — costs nothing.

### 2.5 Can any statistical verifier ever graduate?

Gate 2 makes semantic fidelity a hard gate; §49.1 requires that "every substantive span maps to approved provenance." Checking that requires a semantic judge at least as capable as the generator — which the spec correctly classifies as untrusted and starts warning-only. The spec is rigorous about *qualification procedure* (§49.5) but silent on the live possibility that no statistical verifier ever qualifies, leaving the owner as the sole semantic verifier for every draft, forever — a per-draft cost that routine mode exists to avoid. The plan needs a stated fallback for "verification is permanently manual."

### 2.6 The "small" trusted core is not small

§40.1's trusted core includes canonical serialization, content digests, a product partial order over seven exposure dimensions with three-valued coverage, discriminated-union validation, and fingerprint-invalidation cascades. The `audience_state` schema alone is ~70 lines of nested unions. Canonical-serialization-plus-digest over evolving YAML schemas is a known engineering tarpit. For one user, this core is plausibly months of work before the first draft is generated — and it sits in the path of Phase -1C via the `schema_version: 0` canonicalization requirements.

### 2.7 Statistical power is asserted, not designed

The spec demands predeclared numeric thresholds (good) but never confronts whether ~20–30 paired intents split three ways, judged by one fatigable owner across four conditions, can detect any effect worth predeclaring. Likewise -1C: two to four weeks of routine messages across three arms. The risk is a preregistration apparatus wrapped around an experiment with no power to reject anything.

### 2.8 The solo-operator load is nowhere modeled

One person is simultaneously implementer, subject, judge, analyst, and review board. The spec cites Sculley et al. (hidden technical debt: importers, adapters, identity resolution dominate cost) but does not apply its conclusion to the plan's shape: twelve suggested components, five IRs, and a certificate system, maintained by one person who also has a life to communicate about.

## 3. The tool-choice anchoring: was "LLM as realizer" ever decided?

### 3.1 Evidence the conclusion was jumped to

- The spec says "generative models are replaceable realizers" — but *replaceable* means swappable with another LLM. There is no decision point on whether the realizer should be a generative model at all.
- **Every experimental arm is the same LLM under different prompting.** The §58.4 condition table — generic same-model, Pando core, correct control, wrong control, evidence conditions — is entirely LLM-internal. H2's framing ("corpus beats register instruction alone") compares prompting regimes. The unaided arm is a human baseline, not an alternative-tool baseline. No non-generative system appears anywhere in the plan.
- **The literature selection baked in the conclusion.** The NLP bibliography is entirely LLM-era personalization (LaMP, OPPU, PER-PCS, TinyStyler, steering vectors). Meanwhile Pando's pipeline — IntentIR/Cambium determining content, MannerIR doing microplanning, a realizer doing surface realization — is a near-exact reinvention of the classical Reiter & Dale NLG architecture (content determination → sentence planning → surface realization), and that literature is uncited. The project rederived the reference architecture of pre-neural NLG, then assigned its hardest stage to the tool class that was culturally current, without evaluation.
- **Asymmetric baseline discipline.** §84 mandates that complex style *measurement* instruments must beat simple stylometric baselines to earn use. No equivalent rule forces the LLM *realizer* to beat simple generation baselines. The measurement side got the skepticism; the generation side got a pass.

### 3.2 Requirements decomposition vs. tool classes

Mapping what the system needs onto what the literature says each part requires:

| Layer | What it needs | Right tool class per the literature |
|---|---|---|
| **Meaning (Cambium)** | Owner-supplied propositions; INV-11 forbids model contribution | Deterministic compiler. No generative capability needed. This is also the novel part of the project. |
| **Membership (Sapwood)** | Partner-specific lexical memory (conceptual pacts), discrete enregistered markers | Registry + policy — a database. The LLM's only relationship to this layer is adversarial: it must be *prevented* from breaking pacts and leaking markers. |
| **Manner, shallow** | Capitalization, punctuation, contractions, fragmentation, greeting/closing ceremony, emoji propensity, brevity — a majority of the §34 capsule dimensions | Deterministic surface transforms, enforceable with perfect reliability. Audience design in text is realized substantially through these low-level variables; char n-grams and function words remain brutal stylometric baselines for the same reason. |
| **Manner, deep** | Warmth, irony, indirectness, pragmatic register | Genuinely requires a model with pragmatic competence. LLM territory, with weak controllability. |
| **Composition** | Gluing approved propositions into fluent connected text honoring relational obligations | LLMs without rival. Grammar-based realizers (SimpleNLG, OpenCCG) died for coverage reasons; a solo developer cannot grammar-engineer open-domain chat. But this is the connective-tissue role — where individual voice matters least. |
| **Intent structuring** | Parsing "decline warmly, mention Thursday" into an IntentIR proposal | Language understanding — the LLM's most defensible role, which the spec relegates to a side channel. |
| **Verification** | Span-to-proposition provenance | The generative realizer *creates* this problem. Assembled-by-construction systems get provenance for free; generated text requires expensive reconstruction by another untrusted model. §49's cost was never priced against the tool choice that caused it. |

Summary: the LLM is clearly right for composition and intent structuring, plausibly needed for deep-pragmatic manner, unnecessary for membership and meaning, and possibly worse than deterministic enforcement for shallow manner. The architecture placed it at the center and its validated roles at the periphery.

### 3.3 Three tool classes, not one

"LLM" in the spec means one thing: a generic instruction-tuned model steered by prompt. The realistic space has three classes:

1. **Generic LLM, prompted** — capsules, register instructions, retrieved exemplars in context. Every experimental arm through Phase 4, until rung 6 of the evidence ladder.
2. **Small local LM adapted on the owner's corpus** — LoRA or fine-tune whose weights absorb the owner's token statistics directly. Idiolect as measured by stylometry *is* largely token statistics; an adapted model captures them natively rather than impersonating them from a description.
3. **Non-generative** — retrieval, templates, deterministic transforms.

The §37 evidence ladder orders these by evidence-footprint minimization — a privacy/parsimony ordering — and thereby sorts the mechanistically most direct voice tool (class 2) last. Those are different orderings that got merged. The merge quietly guarantees that H2's committed experiments compare prompting regimes on a generic model before the strongest voice condition is ever run. If H2-A returns "capsule adds little over register instruction," that is a finding about *prompting*, and the plan's structure invites misreading it as a finding about whether the corpus can produce the owner's voice.

The privacy rationale for deferring adaptation is also unusually weak in this project: everything is local by invariant, the corpus sits on the owner's disk regardless, and a LoRA on a small local model is a weekend on consumer hardware. The real costs of class 2 — memorization/regurgitation (where §49.3 earns its keep) and version maintenance — are operational costs to measure, not reasons to sequence it behind five prompting variants.

### 3.4 The missing baseline: retrieve-and-edit

Between "unaided" and "LLM" sits a system class the plan never tests, which is simultaneously the cheapest system and the strongest voice-fidelity baseline: **nearest-neighbor retrieval over the owner's own prior messages in the same register, surfaced for light editing.**

- Voice fidelity is perfect by construction — it literally is the owner's phrasing.
- Provenance is perfect by construction.
- Membership safety is inherited from the source context, with the policy layer applying identically.
- The paradigm predates LLMs (retrieve-and-edit; prototype-then-edit).
- It matters doubly because Phase -1C targets routine low-stakes messages — for most people, a heavily repetitive class. For exactly the message population the product bet is tested on, a search index may dominate a compiler.

This yields the sharp falsifiable question the plan currently lacks:

> **H2-0: can any generative condition beat retrieve-and-edit from the owner's own corpus on routine messages?**

If no — the generative apparatus is unjustified for the routine tier and the realizer should be retrieval with the LLM demoted to smoothing. If yes — the LLM is earned with evidence instead of assumption.

## 4. Reorientation

### 4.1 Freeze the spec

Declare v5.1.1 terminal until contradicted by an experimental result or an implementation discovery. No further review cycles. The standing rule: **the spec may now only shrink, or change in response to evidence.**

### 4.2 Re-sequence from spec order to kill-probability order

Before any Phase -1A ceremony, run the cheap kill-tests. None requires the protocol apparatus; several require no code.

| # | Probe | Cost | What it can kill or resize |
|---|---|---|---|
| P1 | Open real exports; hand-inspect ~100 messages against the Phase 1 scorecard; measure message-length distribution, near-duplicate rate in routine registers, and the shallow/deep split of register differences | Hours, no code | §2.1; much of Part VII; sizes the retrieval opportunity (§3.4) and the shallow-manner opportunity (§3.2) |
| P2 | Blind self-recognition: ~20 masked trials — held-out own messages vs. (a) generic-model register imitation, (b) generic output with the owner's surface statistics deterministically applied, (c) if P1 permits, a cheap LoRA on the surviving corpus | A weekend | §2.2; the three-tool-class question in one experiment; if (b) approaches recognition, voice is substantially a surface phenomenon and tool requirements collapse downward |
| P3 | Prompt-poke one local and one frontier model: do coarse register instructions move output in the intended direction? Monotonically? At what granularity does control dissolve? | A day | §2.3; most of the register-path/interpolation machinery in Part VIII |
| P4 | Paper-prototype timing: state intent + audience vs. just write, ~20 real routine messages | Free | §2.4; the -1C venue-rigging problem |
| P5 | Grep-grade retrieve-and-edit index over the P1 corpus; use it live for a week alongside normal drafting | A day | §3.4; establishes H2-0 informally before it is formalized |

Any loud failure triggers spec subtraction before protocol work. Passing gives Phase -1A an empirical floor.

### 4.3 Build the skeleton as a disposable

The spec already grants permission (`schema_version: 0`, "manual capture without manual YAML," routine mode) and then re-encumbers it with canonicalization notes and digest binding. For Phase -1, the trusted computing base actually required is: **a local script with no network send path, and a human who presses send.** One file, YAML-frontmatter markdown as the store, log lines as certificates. If -1C succeeds, it gets rewritten with real knowledge; if it fails, the loss is a week, not a quarter.

### 4.4 Reclassify the spec's contents by temperature

Roughly a fifth of the document is durable and should be treated as normative: Part 0, the invariants, the gate hierarchy, the condition definitions (especially wrong-control), the non-goals. The schemas, component boundaries, and process machinery are *speculation to be re-derived from working code* — a reference shelf, not a build contract. The document currently presents both at equal obligation, which is why it reads as 4,500 binding lines.

### 4.5 Close the baseline asymmetry

Add one evaluation principle: just as a style instrument must beat character n-grams to earn use, **the generative realizer must beat retrieve-and-edit and deterministic-transform baselines to earn its verification overhead.** Amend the §58.4 condition table with the retrieve-and-edit arm and H2-0.

### 4.6 Read the missing shelf

Before -1A: Reiter & Dale (the architecture already reinvented) and the retrieve-and-edit line (Hashimoto et al.; Guu et al.). Not for wholesale adoption — to know which of the five compiler stages have decades of prior answers and which are genuinely open.

### 4.7 Start the ledger honestly

First entry: a retroactive estimate of spec-authoring hours to date under `research_protocol`. That number will enforce the subtraction discipline more effectively than §0.6.

### 4.8 Likely end state

Not "LLM vs. not" but a repositioning: deterministic policy compiler (already LLM-free, and the novel contribution), retrieval-first realization for routine traffic, deterministic surface-manner enforcement, and a generative model held for composition of novel content and intent structuring — the two roles the literature supports. That is a cheaper system with a smaller trusted-verification burden, and every probe needed to confirm or kill it is in §4.2.

---

## 5. Review Fidelity Check (per §0E)

1. **Does Part 0 still describe the document that follows it?** Yes. The document's defect is not drift from founding intent but accumulated mass in service of it.
2. **Is every founding hypothesis still covered by a committed experiment?** Yes — H1 (Phase 3A), H2 (Phase 4B), H3 (Phase 2 + Phase 6). Nothing here proposes retiring one. This review proposes *cheaper dominating pre-tests* (P1–P5, H2-0) and a widening of H2's condition space to include non-prompting mechanisms, which strengthens rather than weakens coverage.
3. **Does any recommendation trade against INV-00?** No. The retrieval-first and surface-transform directions, if anything, raise expected voice fidelity (owner's literal phrasing; owner's literal surface statistics). One tension is surfaced as an owner decision rather than resolved here: §4.1's spec freeze would pause the review-metabolism loop of which §0E is itself a part.
