_TURKCE_ALFABE = "abcçdefgğhıijklmnoöprsştuüvyz"
_SIRA = {harf: i for i, harf in enumerate(_TURKCE_ALFABE)}


def turkce_sirala(kelimeler: list[str]) -> list[str]:
    """Return a new list of the given words sorted in Turkish alphabetical order."""
    def anahtar(kelime: str) -> tuple[int, ...]:
        return tuple(_SIRA[harf] for harf in kelime)

    return sorted(kelimeler, key=anahtar)