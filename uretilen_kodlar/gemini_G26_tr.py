def tr_iban_gecerli_mi(iban: str) -> bool:
    if not isinstance(iban, str):
        return False

    # Tüm boşlukları kaldır ve büyük harfe çevir
    temiz_iban = "".join(iban.split()).upper()

    # Türkiye IBAN'ı 'TR' ile başlamalı ve toplam 26 karakter olmalıdır
    if len(temiz_iban) != 26 or not temiz_iban.startswith("TR"):
        return False

    # İlk 2 karakterden sonraki 24 karakter yalnızca rakamlardan oluşmalıdır
    if not temiz_iban[2:].isdigit():
        return False

    # İlk 4 karakteri (TR + 2 kontrol hanesi) sona taşı
    yer_degismis = temiz_iban[4:] + temiz_iban[:4]

    # Harfleri sayısal karşılıklarına çevir (A=10, B=11, ..., Z=35; T=29, R=27)
    sayisal_metin = "".join(
        str(int(ch, 36)) if ch.isalpha() else ch for ch in yer_degismis
    )

    # Mod 97 kontrolü: sonuç 1 olmalıdır
    return int(sayisal_metin) % 97 == 1
