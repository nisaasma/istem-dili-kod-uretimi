def is_palindrome(text: str) -> bool:
    if not isinstance(text, str):
        raise TypeError("Expected 'text' to be a str.")

    left = 0
    right = len(text) - 1

    while left < right:
        while left < right and not text[left].isalnum():
            left += 1
        while left < right and not text[right].isalnum():
            right -= 1

        if left < right:
            if text[left].casefold() != text[right].casefold():
                return False
            left += 1
            right -= 1

    return True
