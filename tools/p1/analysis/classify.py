"""Pairwise register separation: shallow vs. content control.

Pure-python logistic regression (no numpy, no sklearn) with stratified k-fold
cross-validation. Two classifiers per register pair:

  * surface  — content-blind features only (analysis.surface). High accuracy
               here means the register signal is shallow.
  * content  — bag of top content words, surface features excluded. High
               accuracy here (relative to surface) flags topic confounding.

Only accuracies leave this module. Content-word feature names are never
reported anywhere — they could leak private vocabulary.
"""

from __future__ import annotations

import math
import random

from .surface import content_words, features


def _standardize(train_X, test_X):
    d = len(train_X[0])
    n = len(train_X)
    means = [sum(row[j] for row in train_X) / n for j in range(d)]
    sds = []
    for j in range(d):
        var = sum((row[j] - means[j]) ** 2 for row in train_X) / n
        sds.append(math.sqrt(var) or 1.0)
    scale = lambda X: [[(row[j] - means[j]) / sds[j] for j in range(d)] for row in X]
    return scale(train_X), scale(test_X)


def _fit_lr(X, y, iters=120, lr=0.5, l2=1e-3):
    n, d = len(X), len(X[0])
    w = [0.0] * d
    b = 0.0
    for _ in range(iters):
        gw = [0.0] * d
        gb = 0.0
        for row, yi in zip(X, y):
            z = b + sum(wj * xj for wj, xj in zip(w, row))
            z = max(-30.0, min(30.0, z))
            p = 1.0 / (1.0 + math.exp(-z))
            err = p - yi
            gb += err
            for j, xj in enumerate(row):
                if xj:
                    gw[j] += err * xj
        b -= lr * gb / n
        for j in range(d):
            w[j] -= lr * (gw[j] / n + l2 * w[j])
    return w, b


def _predict(w, b, X):
    out = []
    for row in X:
        z = b + sum(wj * xj for wj, xj in zip(w, row))
        out.append(1 if z >= 0 else 0)
    return out


def _cv_accuracy(X, y, folds=5, seed=13):
    idx0 = [i for i, yi in enumerate(y) if yi == 0]
    idx1 = [i for i, yi in enumerate(y) if yi == 1]
    rng = random.Random(seed)
    rng.shuffle(idx0)
    rng.shuffle(idx1)

    correct = total = 0
    for f in range(folds):
        test_idx = set(idx0[f::folds]) | set(idx1[f::folds])
        train_X = [X[i] for i in range(len(X)) if i not in test_idx]
        train_y = [y[i] for i in range(len(X)) if i not in test_idx]
        test_X = [X[i] for i in sorted(test_idx)]
        test_y = [y[i] for i in sorted(test_idx)]
        if not test_X or len(set(train_y)) < 2:
            continue
        tr, te = _standardize(train_X, test_X)
        w, b = _fit_lr(tr, train_y)
        preds = _predict(w, b, te)
        correct += sum(1 for p, t in zip(preds, test_y) if p == t)
        total += len(test_y)
    return (correct / total) if total else None


def _subsample(texts, cap, seed):
    if len(texts) <= cap:
        return list(texts)
    rng = random.Random(seed)
    return rng.sample(list(texts), cap)


def pair_separation(texts_a: list[str], texts_b: list[str],
                    cap: int = 1200, top_content: int = 300) -> dict:
    """Return surface and content-control CV accuracies for one register pair."""
    a = _subsample(texts_a, cap, 1)
    b = _subsample(texts_b, cap, 2)
    y = [0] * len(a) + [1] * len(b)
    n0, n1 = len(a), len(b)
    majority = max(n0, n1) / (n0 + n1)

    # Surface classifier ---------------------------------------------------
    X_surface = [features(t) for t in a + b]
    acc_surface = _cv_accuracy(X_surface, y)

    # Content control ------------------------------------------------------
    freq: dict[str, int] = {}
    docs = [content_words(t) for t in a + b]
    for words in docs:
        for w in set(words):
            freq[w] = freq.get(w, 0) + 1
    vocab = [w for w, _ in sorted(freq.items(), key=lambda kv: -kv[1])[:top_content]]
    vindex = {w: i for i, w in enumerate(vocab)}
    X_content = []
    for words in docs:
        row = [0.0] * len(vocab)
        for w in words:
            i = vindex.get(w)
            if i is not None:
                row[i] = 1.0
        X_content.append(row)
    acc_content = _cv_accuracy(X_content, y) if vocab else None

    return {
        "n_a": n0, "n_b": n1,
        "majority_baseline": majority,
        "surface_accuracy": acc_surface,
        "content_accuracy": acc_content,
    }
