#enrich.py

def enrich(item: dict) -> dict:
    """
    Enrichment v1 (deterministic, untrusted).

    Observes validated content and reports simple content signals.
    Never blocks. Never judges.
    """

    content = item.get("content", "")

    has_question = False
    notes = []
    keyword_counts = {}
    language_hint = "unknown"

    KEYWORDS = [
        "refund",
        "cancel",
        "error",
        "issue",
        "problem",
        "help",
    ]

    if isinstance(content, str):
        stripped = content.strip()
        lowered = stripped.lower()

        # Question detection
        has_question = stripped.endswith("?") or lowered.startswith(
            ("how ", "why ", "what ", "can ", "do ", "is ")
        )

        # Keyword presence (count-based)
        for kw in KEYWORDS:
            count = lowered.count(kw)
            if count > 0:
                keyword_counts[kw] = count

        # Language / script hint
        has_ascii = False
        has_devanagari = False

        for ch in stripped:
            if "a" <= ch.lower() <= "z":
                has_ascii = True
            elif "\u0900" <= ch <= "\u097F":
                has_devanagari = True

        if has_ascii and has_devanagari:
            language_hint = "mixed"
        elif has_devanagari:
            language_hint = "devanagari"
        elif has_ascii:
            language_hint = "ascii"

    else:
        notes.append("content is not a string; enrichment skipped")

    if not has_question and not keyword_counts:
        notes.append("no content signals detected")

    return {
        "content_signals": {
            "has_question": has_question,
            "keyword_counts": keyword_counts,
            "language_hint": language_hint,
        },
        "notes": notes,
    }
