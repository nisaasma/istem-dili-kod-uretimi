def is_palindrome(text: str) -> bool:
    if not isinstance(text, str):
        raise TypeError("Girdi bir string (str) olmalıdır.")

    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]
