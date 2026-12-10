
def vkn_gecerli_mi(vkn: str) -> bool:
    if not isinstance(vkn, str) or len(vkn) != 10 or not vkn.isdigit():
        return False

    toplam = 0

    for i in range(9):
        rakam = int(vkn[i])
        tmp = (rakam + (9 - i)) % 10

        if tmp == 0:
            continue

        sonuc = (tmp * (2 ** (9 - i))) % 9

        if sonuc == 0:
            sonuc = 9

        toplam += sonuc

    kontrol = (10 - (toplam % 10)) % 10

    return int(vkn[9]) == kontrol
