def most_frequent_word(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("text bir string olmalı")
    kelimeler = text.lower().split()
    if not kelimeler:
        raise ValueError("metinde kelime yok")
    sayac = {}
    for k in kelimeler:
        sayac[k] = sayac.get(k, 0) + 1
    en_cok = max(sayac.values())
    return min(k for k, s in sayac.items() if s == en_cok)
