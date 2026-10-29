def is_palindrome(text: str) -> bool:
    if not isinstance(text, str):
        raise TypeError("text bir string olmalı")
    temiz = [c.lower() for c in text if c.isalnum()]
    return temiz == temiz[::-1]
