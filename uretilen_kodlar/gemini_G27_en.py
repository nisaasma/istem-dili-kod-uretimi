def vkn_gecerli_mi(vkn: str) -> bool:
    if not isinstance(vkn, str) or len(vkn) != 10 or not all("0" <= ch <= "9" for ch in vkn):
        return False

    toplam = 0
    for i in range(9):
        rakam = int(vkn[i])
        agirlik = 9 - i
        tmp = (rakam + agirlik) % 10

        if tmp != 0:
            deger = (tmp * (2**agirlik)) % 9
            if deger == 0:
                deger = 9
        else:
            deger = 0

        toplam += deger

    kontrol_hanesi = (10 - (toplam % 10)) % 10
    return kontrol_hanesi == int(vkn[9])
