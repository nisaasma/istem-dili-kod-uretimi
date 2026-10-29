def is_balanced(text: str) -> bool:
    if not isinstance(text, str):
        raise TypeError("text bir string olmalı")
    eslesme = {")": "(", "]": "[", "}": "{"}
    yigin = []
    for c in text:
        if c in "([{":
            yigin.append(c)
        elif c in eslesme:
            if not yigin or yigin.pop() != eslesme[c]:
                return False
    return not yigin
