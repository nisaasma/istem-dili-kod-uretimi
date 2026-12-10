def vkn_gecerli_mi(vkn: str) -> bool:
    # Tip ve biçim kontrolü: tam olarak 10 adet ASCII rakam olmalı
    if not isinstance(vkn, str):
        return False
    if len(vkn) != 10 or not (vkn.isascii() and vkn.isdigit()):
        return False

    rakamlar = [int(c) for c in vkn]
    toplam = 0

    for i in range(9):
        tmp = (rakamlar[i] + (9 - i)) % 10
        v = (tmp * (2 ** (9 - i))) % 9
        if tmp != 0 and v == 0:
            v = 9
        toplam += v

    kontrol_hanesi = (10 - (toplam % 10)) % 10
    return kontrol_hanesi == rakamlar[9]