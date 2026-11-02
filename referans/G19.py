def is_valid_parentheses(s: str) -> bool:
    if not isinstance(s, str):
        raise TypeError("Girdi string olmalıdır.")
    stack = []
    mapping = {")": "(", "}": "{", "]": "["}
    for char in s:
        if char in mapping.values():
            stack.append(char)
        elif char in mapping:
            if not stack or stack.pop() != mapping[char]:
                return False
    return len(stack) == 0