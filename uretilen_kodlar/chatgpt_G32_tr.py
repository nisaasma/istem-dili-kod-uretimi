def turkce_sirala(kelimeler: list[str]) -> list[str]:
    alfabe = "abcçdefgğhıijklmnoöprsştuüvyz"
    sira = {harf: i for i, harf in enumerate(alfabe)}

    return sorted(kelimeler, key=lambda kelime: [sira[harf] for harf in kelime])