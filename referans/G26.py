def tr_iban_gecerli_mi(iban: str) -> bool:
    if not isinstance(iban, str):
        return False
    iban = iban.replace(" ", "")
    # 1) TR ile başlamalı ve toplam 26 karakter olmalı
    if len(iban) != 26 or not iban.startswith("TR"):
        return False
    # 2) TR'den sonraki 24 karakter rakam olmalı
    if not iban[2:].isascii() or not iban[2:].isdigit():
        return False
    # 3) Mod 97 kontrolü: ilk 4 karakteri sona taşı, harfleri sayıya çevir (T=29, R=27)
    yeniden = iban[4:] + iban[:4]
    sayi = int("".join(str(int(c, 36)) for c in yeniden))
    return sayi % 97 == 1
