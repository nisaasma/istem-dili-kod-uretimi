def is_valid_parentheses(s: str) -> bool:
    if not isinstance(s, str):
        raise TypeError("Girdi bir string olmalıdır.")

    pairs = {")": "(", "]": "[", "}": "{"}
    openings = set(pairs.values())
    stack: list[str] = []

    for ch in s:
        if ch in openings:
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()

    return len(stack) == 0
