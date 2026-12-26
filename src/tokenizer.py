def tokenize_bm25(text: str) -> list[str]:
    ALLOWED: str = "abcdefghijklmnopqrstuvwxyz0123456789"
    NOT_ALLOWED: set[str] = {
        "a",
        "an",
        "the",
        "i",
        "it",
        "this",
        "that",
        "is",
        "are",
        "was",
        "were",
        "be",
        "can",
        "do",
        "does",
        "did",
        "to",
        "of",
        "in",
        "on",
        "for",
        "with",
        "by",
        "from",
        "as",
        "at",
        "and",
        "or",
        "what",
        "which",
        "how",
        "when",
        "where",
    }


    words = []
    word = ""

    for char in text.lower():
        if char in ALLOWED:
            word += char

        elif word:
            if (
                word not in NOT_ALLOWED
                and 2 <= len(word) <= 30
                and not word.isdigit()
            ):
                words.append(word)
            word = ""

    #if word and word not in NOT_ALLOWED:
    if word:
        words.append(word)

    return words
