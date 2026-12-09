def compress(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("Girdi bir str olmalıdır.")

    if not text:
        return ""

    parts: list[str] = []
    current_char = text[0]
    count = 1

    for char in text[1:]:
        if char == current_char:
            count += 1
        else:
            parts.append(f"{current_char}{count}")
            current_char = char
            count = 1

    parts.append(f"{current_char}{count}")
    return "".join(parts)
