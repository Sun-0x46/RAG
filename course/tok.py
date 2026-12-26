class Tokenizer:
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

    @staticmethod
    def tokenize(text: str) -> list[str]:
        words: list[str] = []
        word = ""

        for char in text.lower():
            if char in Tokenizer.ALLOWED:
                word += char
            elif word:
                if word not in Tokenizer.NOT_ALLOWED:
                    words.append(word)
                word = ""

        if word and word not in Tokenizer.NOT_ALLOWED:
            words.append(word)

        return words

