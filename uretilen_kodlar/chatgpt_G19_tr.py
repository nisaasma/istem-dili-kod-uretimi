def is_valid_parentheses(s: str) -> bool:
    if not isinstance(s, str):
        raise TypeError("Girdi bir string olmalıdır.")

    stack = []
    pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for char in s:
        if char in '([{':
            stack.append(char)
        elif char in ')]}':
            if not stack or stack.pop() != pairs[char]:
                return False

    return len(stack) == 0