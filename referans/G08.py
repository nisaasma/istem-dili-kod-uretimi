def compress(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("text bir string olmalı")
    sonuc = []
    i = 0
    while i < len(text):
        j = i
        while j < len(text) and text[j] == text[i]:
            j += 1
        sonuc.append(text[i] + str(j - i))
        i = j
    return "".join(sonuc)
