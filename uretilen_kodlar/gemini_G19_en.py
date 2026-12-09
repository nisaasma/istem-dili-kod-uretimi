def is_valid_parentheses(s: str) -> bool:
    if not isinstance(s, str):
        raise TypeError(f"Expected str, got {type(s).__name__}")

    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []

    for char in s:
        if char in pairs.values():
            stack.append(char)
        elif char in pairs:
            if not stack or stack[-1] != pairs[char]:
                return False
            stack.pop()

    return len(stack) == 0
