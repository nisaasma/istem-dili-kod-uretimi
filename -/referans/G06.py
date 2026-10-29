def reverse_words(sentence: str) -> str:
    if not isinstance(sentence, str):
        raise TypeError("sentence bir string olmalı")
    return " ".join(reversed(sentence.split()))
