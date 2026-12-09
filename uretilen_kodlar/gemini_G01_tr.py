def count_words(text: str) -> int:
    if not isinstance(text, str):
        raise TypeError("text parametresi bir string (str) olmalıdır.")

    return len(text.split())
