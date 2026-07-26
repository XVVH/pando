"""Surface (shallow) feature extraction.

Every feature here is deliberately content-blind: lengths, punctuation, casing,
contractions, emoji/emote density, and function-word rates. If a classifier on
these alone separates two registers, the register signal is substantially a
surface phenomenon — which is exactly what P1 is designed to find out.
"""

from __future__ import annotations

import re

# ~110 common English function words (pronouns, determiners, prepositions,
# conjunctions, auxiliaries, common adverbs). Frequencies of these are the
# classic stylometric signal and carry no topical content.
FUNCTION_WORDS = [
    "i", "you", "he", "she", "it", "we", "they", "me", "him", "her", "us",
    "them", "my", "your", "his", "its", "our", "their", "mine", "yours",
    "this", "that", "these", "those", "a", "an", "the", "some", "any", "no",
    "each", "every", "either", "neither", "both", "all", "few", "many",
    "much", "more", "most", "other", "such", "what", "which", "who", "whom",
    "whose", "and", "or", "but", "nor", "so", "yet", "if", "then", "than",
    "because", "while", "although", "though", "unless", "until", "when",
    "where", "why", "how", "not", "very", "too", "also", "just", "only",
    "even", "still", "again", "here", "there", "now", "always", "never",
    "maybe", "probably", "actually", "really", "quite", "rather", "pretty",
    "in", "on", "at", "by", "for", "with", "about", "against", "between",
    "into", "through", "during", "before", "after", "above", "below", "to",
    "from", "up", "down", "out", "off", "over", "under", "of", "as",
    "be", "am", "is", "are", "was", "were", "been", "being", "have", "has",
    "had", "do", "does", "did", "will", "would", "shall", "should", "can",
    "could", "may", "might", "must", "gonna", "gotta", "kinda", "sorta",
]

# Apostrophe-free contraction / chatspeak forms — surface habits, not topics.
_CHAT_FORMS = {
    "dont", "cant", "wont", "im", "ive", "ill", "id", "youre", "youve",
    "thats", "whats", "isnt", "arent", "wasnt", "didnt", "doesnt", "hasnt",
    "havent", "wouldnt", "couldnt", "shouldnt", "lets", "theres", "u", "ur",
    "rn", "tbh", "idk", "imo", "imho", "lol", "lmao", "omg", "wtf", "brb",
    "btw", "fwiw", "afaik", "iirc", "smh", "ngl", "fr", "ty", "thx", "np",
    "pls", "plz", "bc", "cuz", "tho", "prob", "def", "rly",
}

_WORD_RE = re.compile(r"[A-Za-z']+")
_EMOJI_RE = re.compile(
    "[\U0001F000-\U0001FAFF☀-➿⬀-⯿️‍]"
)
_EMOTE_RE = re.compile(r":\w{2,}:")
_URL_RE = re.compile(r"https?://\S+")
_ELONG_RE = re.compile(r"([a-zA-Z])\1{2,}")
_APOS_CONTR_RE = re.compile(r"\b\w+'(?:s|t|re|ve|ll|d|m)\b", re.IGNORECASE)

# Interpretable subset surfaced in the aggregate report.
REPORT_FEATURES = [
    "n_words", "terminal_punct", "lower_start", "caps_ratio",
    "contraction_per_100w", "chatform_per_100w", "emoji_per_100c",
    "emote_per_100w", "exclaim_per_100c", "question_per_100c",
    "elongation_per_100w", "comma_per_100w",
]

FEATURE_NAMES = [
    "n_chars", "n_words", "avg_word_len", "terminal_punct", "lower_start",
    "caps_ratio", "allcaps_word_per_100w", "digit_density",
    "contraction_per_100w", "chatform_per_100w", "emoji_per_100c",
    "emote_per_100w", "url_per_100w", "elongation_per_100w",
    "exclaim_per_100c", "question_per_100c", "ellipsis_per_100c",
    "comma_per_100w", "period_per_100c",
] + [f"fw:{w}" for w in FUNCTION_WORDS]


def features(text: str) -> list[float]:
    n_chars = len(text)
    words = _WORD_RE.findall(text)
    n_words = len(words)
    lowered = [w.lower() for w in words]
    alpha = [c for c in text if c.isalpha()]
    per100c = 100.0 / n_chars if n_chars else 0.0
    per100w = 100.0 / n_words if n_words else 0.0

    first_alpha = next((c for c in text if c.isalpha()), "")

    vec = [
        float(n_chars),
        float(n_words),
        (sum(len(w) for w in words) / n_words) if n_words else 0.0,
        1.0 if text.rstrip()[-1:] in ".!?" else 0.0,
        1.0 if first_alpha.islower() else 0.0,
        (sum(1 for c in alpha if c.isupper()) / len(alpha)) if alpha else 0.0,
        sum(1 for w in words if len(w) > 1 and w.isupper()) * per100w,
        (sum(1 for c in text if c.isdigit()) / n_chars) if n_chars else 0.0,
        len(_APOS_CONTR_RE.findall(text)) * per100w,
        sum(1 for w in lowered if w in _CHAT_FORMS_SET) * per100w,
        len(_EMOJI_RE.findall(text)) * per100c,
        len(_EMOTE_RE.findall(text)) * per100w,
        len(_URL_RE.findall(text)) * per100w,
        len(_ELONG_RE.findall(text)) * per100w,
        text.count("!") * per100c,
        text.count("?") * per100c,
        (text.count("...") + text.count("…")) * per100c,
        text.count(",") * per100w,
        text.count(".") * per100c,
    ]

    counts: dict[str, int] = {}
    for w in lowered:
        counts[w] = counts.get(w, 0) + 1
    vec.extend(counts.get(w, 0) * per100w for w in FUNCTION_WORDS)
    return vec


_CHAT_FORMS_SET = set(_CHAT_FORMS)


def content_words(text: str) -> list[str]:
    """Words with function words removed — used only for the topic-confound
    control classifier. Never written to any report."""
    fw = set(FUNCTION_WORDS)
    return [w.lower() for w in _WORD_RE.findall(text)
            if len(w) > 2 and w.lower() not in fw and w.lower() not in _CHAT_FORMS_SET]
