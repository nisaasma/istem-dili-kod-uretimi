def tr_iban_gecerli_mi(iban: str) -> bool:
    """
    Verilen metnin geçerli bir Türkiye IBAN numarası olup olmadığını kontrol eder.

    Türkiye IBAN yapısı (26 karakter):
        TR + 2 kontrol hanesi + 5 banka kodu + 1 rezerv hane ('0') + 16 hesap numarası

    Boşluklar yok sayılır. Kontrol, ISO 13616 / ISO 7064 mod-97 algoritmasıyla yapılır.
    """
    if not isinstance(iban, str):
        return False

    # Boşlukları kaldır, harfleri büyük harfe çevir
    temiz = "".join(iban.split()).upper()

    # Uzunluk ve ülke kodu kontrolü
    if len(temiz) != 26 or not temiz.startswith("TR"):
        return False

    # Ülke kodundan sonraki 24 karakter yalnızca ASCII rakam olmalı
    govde = temiz[2:]
    if not (govde.isascii() and govde.isdigit()):
        return False

    # Banka kodundan sonraki rezerv hane Türkiye'de '0' olmalı
    if temiz[9] != "0":
        return False

    # Mod-97 kontrolü: ilk 4 karakteri sona taşı, harfleri sayıya çevir (A=10 ... Z=35)
    yeniden_dizili = temiz[4:] + temiz[:4]
    sayisal = "".join(
        str(ord(k) - 55) if k.isalpha() else k
        for k in yeniden_dizili
    )

    return int(sayisal) % 97 == 1


if __name__ == "__main__":
    ornekler = [
        "TR33 0006 1005 1978 6457 8413 26",  # geçerli (örnek IBAN)
        "TR330006100519786457841326",        # geçerli, boşluksuz
        "tr33 0006 1005 1978 6457 8413 26",  # geçerli, küçük harf
        "TR34 0006 1005 1978 6457 8413 26",  # hatalı kontrol hanesi
        "TR33 0006 1005 1978 6457 8413 2",   # eksik uzunluk
        "DE89 3704 0044 0532 0130 00",       # geçerli ama Alman IBAN'ı
        "",                                  # boş
    ]
    for o in ornekler:
        print(f"{o!r:40} -> {tr_iban_gecerli_mi(o)}")