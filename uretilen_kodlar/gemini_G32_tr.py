TURKCE_ALFABE = "abcçdefgğhıijklmnoöprsştuüvyz"
HARF_SIRASI = {harf: indeks for indeks, harf in enumerate(TURKCE_ALFABE)}


def turkce_sirala(kelimeler: list[str]) -> list[str]:
    return sorted(
        kelimeler,
        key=lambda kelime: [HARF_SIRASI[harf] for harf in kelime],
    )
