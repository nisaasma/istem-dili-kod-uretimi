import re


def tr_iban_gecerli_mi(iban: str) -> bool:
    if not isinstance(iban, str):
        return False

    # Tüm boşlukları kaldır ve büyük harfe çevir
    temiz_iban = re.sub(r"\s+", "", iban).upper()

    # Türkiye IBAN'ı toplam 26 karakter olmalıdır:
    # TR (2) + Kontrol basamağı (2) + Banka kodu (5) + Rezerv (1) + Hesap no (16)
    if not re.fullmatch(r"TR\d{24}", temiz_iban):
        return False

    # İlk 4 karakteri (TRxx) sona taşı
    duzenlenmis = temiz_iban[4:] + temiz_iban[:4]

    # Harfleri sayısal karşılıklarına çevir (A=10, B=11, ..., Z=35)
    sayisal_metin = "".join(
        str(int(karakter, 36)) if karakter.isalpha() else karakter
        for karakter in duzenlenmis
    )

    # Mod 97 doğrulaması: geçerli IBAN için kalan 1 olmalıdır
    return int(sayisal_metin) % 97 == 1
