def is_valid_parentheses(s: str) -> bool:
    if not isinstance(s, str):
        raise TypeError("Expected 's' to be a string.")

    bracket_pairs = {
        ")": "(",
        "]": "[",
        "}": "{",
    }
    opening_brackets = set(bracket_pairs.values())
    stack: list[str] = []

    for char in s:
        if char in opening_brackets:
            stack.append(char)
        elif char in bracket_pairs:
            if not stack or stack[-1] != bracket_pairs[char]:
                return False
            stack.pop()

    return len(stack) == 0
