def is_palindrome(text: str) -> bool:
    if not isinstance(text, str):
        raise TypeError("Expected a string for 'text'")

    left, right = 0, len(text) - 1

    while left < right:
        while left < right and not text[left].isalnum():
            left += 1
        while left < right and not text[right].isalnum():
            right -= 1

        if left < right:
            if text[left].lower() != text[right].lower():
                return False
            left += 1
            right -= 1

    return True
