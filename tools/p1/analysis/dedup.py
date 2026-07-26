"""Near-duplicate measurement: how repetitive is the owner's routine writing?

For each register, messages are processed in chronological order and each is
asked: does a *prior* message exist that is (a) an exact normalized match, or
(b) a near match (character-3-gram Jaccard >= threshold)? The resulting rates
size the retrieve-and-edit opportunity (review doc §3.4, H2-0).

Near matching uses MinHash (64 permutations, 8x8 LSH bands) so the pass stays
roughly linear. Only rates and cluster-size histograms are reported — never
message text.
"""

from __future__ import annotations

import re
import zlib

_NON_WORD = re.compile(r"[^a-z0-9 ]+")
_WS = re.compile(r"\s+")

_N_PERM = 64
_BANDS = 8
_ROWS = _N_PERM // _BANDS
_SEEDS = [(i * 0x9E3779B1 + 0x85EBCA77) & 0xFFFFFFFF for i in range(_N_PERM)]


def normalize(text: str) -> str:
    t = text.lower()
    t = _NON_WORD.sub(" ", t)
    return _WS.sub(" ", t).strip()


def _shingles(norm: str, k: int = 3) -> set[str]:
    if len(norm) < k:
        return {norm} if norm else set()
    return {norm[i:i + k] for i in range(len(norm) - k + 1)}


class _ShingleHasher:
    """Memoized per-shingle hash vectors (the vocabulary is small)."""

    def __init__(self):
        self._memo: dict[str, list[int]] = {}

    def hashes(self, sh: str) -> list[int]:
        v = self._memo.get(sh)
        if v is None:
            base = zlib.crc32(sh.encode())
            v = [(base ^ seed) * 0x01000193 & 0xFFFFFFFF for seed in _SEEDS]
            self._memo[sh] = v
        return v


def _minhash(shingles: set[str], hasher: _ShingleHasher) -> tuple:
    mins = [0xFFFFFFFF] * _N_PERM
    for sh in shingles:
        for i, h in enumerate(hasher.hashes(sh)):
            if h < mins[i]:
                mins[i] = h
    return tuple(mins)


def _jaccard(a: set, b: set) -> float:
    if not a or not b:
        return 0.0
    inter = len(a & b)
    return inter / (len(a) + len(b) - inter)


def duplicate_stats(texts_chronological: list[str],
                    near_threshold: float = 0.6,
                    min_chars_for_near: int = 15) -> dict:
    """Compute exact/near prior-duplicate rates over a chronological text list."""
    hasher = _ShingleHasher()
    seen_exact: dict[str, int] = {}      # norm -> count
    buckets: dict[tuple, list[int]] = {} # (band, band-slice) -> indices
    shingle_cache: list[set[str] | None] = []

    n = 0
    exact_hits = 0
    near_hits = 0
    strong_near_hits = 0                 # J >= 0.8
    eligible_near = 0

    for text in texts_chronological:
        norm = normalize(text)
        if not norm:
            shingle_cache.append(None)
            continue
        n += 1
        idx = len(shingle_cache)

        is_exact = norm in seen_exact
        if is_exact:
            exact_hits += 1
        seen_exact[norm] = seen_exact.get(norm, 0) + 1

        if len(norm) < min_chars_for_near:
            shingle_cache.append(None)
            continue

        eligible_near += 1
        sh = _shingles(norm)
        shingle_cache.append(sh)
        sig = _minhash(sh, hasher)

        best = 0.0
        checked: set[int] = set()
        keys = []
        for b in range(_BANDS):
            key = (b, sig[b * _ROWS:(b + 1) * _ROWS])
            keys.append(key)
            for j in buckets.get(key, ()):
                if j in checked:
                    continue
                checked.add(j)
                prior = shingle_cache[j]
                if prior:
                    jac = _jaccard(sh, prior)
                    if jac > best:
                        best = jac
        if is_exact:
            best = 1.0
        if best >= near_threshold:
            near_hits += 1
        if best >= 0.8:
            strong_near_hits += 1

        for key in keys:
            buckets.setdefault(key, []).append(idx)

    cluster_hist: dict[str, int] = {}
    for count in seen_exact.values():
        if count > 1:
            bucket = str(count) if count <= 5 else "6+"
            cluster_hist[bucket] = cluster_hist.get(bucket, 0) + 1

    return {
        "messages": n,
        "exact_prior_dupe_rate": (exact_hits / n) if n else 0.0,
        "near_eligible": eligible_near,
        "near_prior_dupe_rate": (near_hits / eligible_near) if eligible_near else 0.0,
        "strong_near_prior_dupe_rate": (strong_near_hits / eligible_near) if eligible_near else 0.0,
        "near_threshold": near_threshold,
        "exact_cluster_size_hist": cluster_hist,
    }
