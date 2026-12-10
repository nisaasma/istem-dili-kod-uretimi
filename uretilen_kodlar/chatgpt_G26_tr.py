def tr_iban_gecerli_mi(iban: str) -> bool:
    if not isinstance(iban, str):
        return False

    # Boşlukları kaldır ve büyük harfe dönüştür.
    iban = iban.replace(" ", "").upper()

    # Türkiye IBAN uzunluğu ve ülke kodu kontrolü.
    if len(iban) != 26 or not iban.startswith("TR"):
        return False

    # IBAN karakterlerinin geçerliliğini kontrol et.
    if not iban.isalnum() or not iban.isascii():
        return False

    # IBAN'ın ilk 4 karakterini sona taşı.
    iban = iban[4:] + iban[:4]

    # Harfleri sayısal değerlere dönüştür.
    sayisal_iban = ""
    for karakter in iban:
        if karakter.isalpha():
            sayisal_iban += str(ord(karakter) - ord('A') + 10)
        else:
            sayisal_iban += karakter

    # MOD 97 kontrolü.
    return int(sayisal_iban) % 97 == 1