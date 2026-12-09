def is_palindrome(text: str) -> bool:
    if not isinstance(text, str):
        raise TypeError("text must be a str")

    filtered = [ch.casefold() for ch in text if ch.isalnum()]
    return filtered == filtered[::-1]
