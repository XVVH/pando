"""Aggregates-only report generation.

The report contains counts, rates, distributions, and accuracies. It MUST NOT
contain message text, contact names, channel names, guild names, or content
words. Register labels are owner-chosen and assumed publishable; everything
else is numeric. This is what makes the report safe to review and commit.
"""

from __future__ import annotations

import statistics
from datetime import datetime, timezone

from .surface import REPORT_FEATURES, FEATURE_NAMES


def _fmt_ts(ts):
    if ts is None:
        return "unknown"
    return datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m")


def _pct(x):
    return "n/a" if x is None else f"{100 * x:.1f}%"


def _quantiles(values):
    if not values:
        return {}
    vs = sorted(values)
    q = lambda p: vs[min(len(vs) - 1, int(p * len(vs)))]
    return {"p25": q(0.25), "median": q(0.5), "p75": q(0.75), "p90": q(0.9)}


def register_summary(texts: list[str], feature_rows: list[list[float]]) -> dict:
    """Aggregate interpretable stats for one register."""
    name_to_idx = {n: i for i, n in enumerate(FEATURE_NAMES)}
    word_counts = [row[name_to_idx["n_words"]] for row in feature_rows]
    out = {"messages": len(texts), "word_quantiles": _quantiles(word_counts)}
    for feat in REPORT_FEATURES:
        idx = name_to_idx[feat]
        vals = [row[idx] for row in feature_rows]
        out[feat] = statistics.mean(vals) if vals else None
    return out


def evaluate_thresholds(thresholds: dict, registers: dict, dedup: dict) -> list[str]:
    """Auto-evaluate the predeclared P1 thresholds; returns human-readable lines."""
    lines = []

    floor_msgs = thresholds.get("viability_min_messages_per_register", 500)
    viable = [r for r, s in registers.items() if s["messages"] >= floor_msgs]
    lines.append(
        f"Viability floor (>= {floor_msgs} owner msgs/register): "
        f"{len(viable)} register(s) pass ({', '.join(sorted(viable)) or 'none'}). "
        f"Requirement: >= 2 → {'PASS' if len(viable) >= 2 else 'FAIL'}"
    )

    hi = thresholds.get("retrieval_high_rate", 0.25)
    lo = thresholds.get("retrieval_low_rate", 0.10)
    for reg, d in sorted(dedup.items()):
        rate = d["near_prior_dupe_rate"]
        verdict = ("retrieval PRIMARY (H2-0 promoted)" if rate >= hi
                   else "retrieval baseline only" if rate <= lo
                   else "intermediate — judgement call")
        lines.append(f"Retrieval signal [{reg}]: near-dupe {_pct(rate)} → {verdict}")

    short = thresholds.get("short_message_median_words", 12)
    for reg, s in sorted(registers.items()):
        med = s["word_quantiles"].get("median")
        if med is not None and med < short:
            lines.append(
                f"Length signal [{reg}]: median {med:.0f} words < {short} → "
                "intent-entry overhead presumption strengthens (P4)"
            )
    return lines


def render(source_metas: list[dict], registers: dict, dedup: dict,
           pairs: dict, thresholds: dict, threshold_lines: list[str],
           generated_note: str) -> str:
    L = []
    L.append("# P1 Aggregate Report")
    L.append("")
    L.append(f"> Generated locally. {generated_note}")
    L.append(">")
    L.append("> This report contains aggregate statistics only — no message text,")
    L.append("> contact names, channel/guild names, or content vocabulary. Review")
    L.append("> before committing anyway; the commit decision is the owner's.")
    L.append("")

    L.append("## Sources parsed")
    L.append("")
    L.append("| Source | Seen | Owner kept | Other side | Skipped | Excluded | Channels | Range |")
    L.append("|---|---:|---:|---:|---:|---:|---:|---|")
    for m in source_metas:
        L.append(
            f"| {m['source']} | {m['total_seen']} | {m['owner_kept']} | "
            f"{m['other_side_seen']} | {m['skipped']} | {m['excluded']} | "
            f"{m['channels']} | {_fmt_ts(m['first_ts'])} – {_fmt_ts(m['last_ts'])} |"
        )
    L.append("")
    for m in source_metas:
        if m["warnings"]:
            L.append(f"**{m['source']} warnings:**")
            L.extend(f"- {w}" for w in m["warnings"])
            L.append("")

    L.append("## Registers")
    L.append("")
    for reg, s in sorted(registers.items()):
        wq = s["word_quantiles"]
        L.append(f"### {reg}")
        L.append("")
        L.append(f"- messages: {s['messages']}")
        if wq:
            L.append(
                f"- words/message: p25 {wq['p25']:.0f}, median {wq['median']:.0f}, "
                f"p75 {wq['p75']:.0f}, p90 {wq['p90']:.0f}"
            )
        L.append(f"- ends with terminal punctuation: {_pct(s.get('terminal_punct'))}")
        L.append(f"- starts lowercase: {_pct(s.get('lower_start'))}")
        L.append(f"- caps ratio (mean): {s.get('caps_ratio', 0):.3f}")
        L.append(f"- contractions /100w: {s.get('contraction_per_100w', 0):.2f}"
                 f"  | chatforms /100w: {s.get('chatform_per_100w', 0):.2f}")
        L.append(f"- emoji /100c: {s.get('emoji_per_100c', 0):.2f}"
                 f"  | emotes /100w: {s.get('emote_per_100w', 0):.2f}")
        L.append(f"- ! /100c: {s.get('exclaim_per_100c', 0):.2f}"
                 f"  | ? /100c: {s.get('question_per_100c', 0):.2f}"
                 f"  | elongation /100w: {s.get('elongation_per_100w', 0):.2f}")
        L.append("")

    L.append("## Near-duplicate rates (retrieval opportunity)")
    L.append("")
    L.append("| Register | Msgs | Exact-prior | Near-prior (J≥{:.1f}) | Strong (J≥0.8) | Near-eligible |".format(
        next(iter(dedup.values()))["near_threshold"] if dedup else 0.6))
    L.append("|---|---:|---:|---:|---:|---:|")
    for reg, d in sorted(dedup.items()):
        L.append(
            f"| {reg} | {d['messages']} | {_pct(d['exact_prior_dupe_rate'])} | "
            f"{_pct(d['near_prior_dupe_rate'])} | {_pct(d['strong_near_prior_dupe_rate'])} | "
            f"{d['near_eligible']} |"
        )
    L.append("")
    L.append("Exact-duplicate cluster sizes (count of clusters, by repeat count):")
    for reg, d in sorted(dedup.items()):
        hist = d["exact_cluster_size_hist"]
        rendered = ", ".join(f"{k}×: {v}" for k, v in sorted(hist.items())) or "none"
        L.append(f"- {reg}: {rendered}")
    L.append("")

    L.append("## Register separation (shallow vs. content control)")
    L.append("")
    L.append("| Pair | n | Majority | Surface acc | Content acc | Reading |")
    L.append("|---|---:|---:|---:|---:|---|")
    for pair, r in sorted(pairs.items()):
        surf, cont = r["surface_accuracy"], r["content_accuracy"]
        if surf is None:
            reading = "insufficient data"
        elif surf >= thresholds.get("shallow_separation_accuracy", 0.85):
            reading = "SHALLOW signal strong"
        elif cont is not None and cont > surf + 0.05:
            reading = "topic-confounded — treat with care"
        else:
            reading = "weak/deep — generative bet strengthens"
        L.append(
            f"| {pair} | {r['n_a']}+{r['n_b']} | {_pct(r['majority_baseline'])} | "
            f"{_pct(surf)} | {_pct(cont)} | {reading} |"
        )
    L.append("")

    L.append("## Predeclared threshold evaluation")
    L.append("")
    L.extend(f"- {line}" for line in threshold_lines)
    L.append("")
    L.append("*(Thresholds are the owner's predeclared values from the P1 protocol;")
    L.append("edit them there, before results, not here, after.)*")
    L.append("")
    return "\n".join(L)
