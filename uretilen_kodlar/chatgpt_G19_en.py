def is_valid_parentheses(s: str) -> bool:
    if not isinstance(s, str):
        raise TypeError("Input must be a string")

    stack = []
    matching = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for char in s:
        if char in '([{':
            stack.append(char)
        elif char in ')]}':
            if not stack or stack.pop() != matching[char]:
                return False
        else:
            return False

    return len(stack) == 0