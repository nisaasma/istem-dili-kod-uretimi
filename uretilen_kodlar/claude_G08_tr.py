def compress(text: str) -> str:
    """
    Art arda gelen aynı karakterleri, karakterin kendisi ve tekrar sayısıyla değiştirir.

    Örnek:
        compress("aaabcc")  -> "a3b1c2"
        compress("aAa")     -> "a1A1a1"
        compress("")        -> ""
    """
    if not isinstance(text, str):
        raise TypeError(f"text bir str olmalı, {type(text).__name__} verildi")

    if not text:
        return ""

    parts = []
    current = text[0]
    count = 1

    for ch in text[1:]:
        if ch == current:
            count += 1
        else:
            parts.append(f"{current}{count}")
            current = ch
            count = 1

    parts.append(f"{current}{count}")
    return "".join(parts)