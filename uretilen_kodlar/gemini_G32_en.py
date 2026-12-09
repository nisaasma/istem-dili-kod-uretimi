TURKISH_ALPHABET = "abcçdefgğhıijklmnoöprsştuüvyz"
TURKISH_ORDER = {char: idx for idx, char in enumerate(TURKISH_ALPHABET)}


def turkce_sirala(kelimeler: list[str]) -> list[str]:
    return sorted(
        kelimeler,
        key=lambda kelime: tuple(TURKISH_ORDER.get(ch, len(TURKISH_ALPHABET)) for ch in kelime),
    )
