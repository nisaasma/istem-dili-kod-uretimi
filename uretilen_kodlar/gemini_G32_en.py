TURKCE_ALFABE = "abcçdefgğhıijklmnoöprsştuüvyz"
ONCELIK = {harf: indeks for indeks, harf in enumerate(TURKCE_ALFABE)}


def turkce_sirala(kelimeler: list[str]) -> list[str]:
    return sorted(kelimeler, key=lambda kelime: [ONCELIK[harf] for harf in kelime])
