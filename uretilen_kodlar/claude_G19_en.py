def is_valid_parentheses(s: str) -> bool:
    """
    Return True if every bracket in s is closed by the same type of bracket,
    in the correct order. Otherwise return False.

    Supported brackets: (), [], {}.
    Characters that are not brackets are ignored.

    Raises:
        TypeError: If s is not a string.
    """
    if not isinstance(s, str):
        raise TypeError(f"Expected a string, got {type(s).__name__}")

    pairs = {")": "(", "]": "[", "}": "{"}
    openers = set(pairs.values())
    stack = []

    for ch in s:
        if ch in openers:
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()

    return not stack