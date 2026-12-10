def vkn_gecerli_mi(vkn: str) -> bool:
    if not isinstance(vkn, str) or len(vkn) != 10:
        return False

    if not vkn.isdigit():
        return False

    digits = [int(d) for d in vkn]

    toplam = 0

    for i in range(9):
        temp = (digits[i] + (9 - i)) % 10
        temp = (temp * (2 ** (9 - i))) % 9

        if temp == 0 and digits[i] + (9 - i) != 0:
            temp = 9

        toplam += temp

    kontrol = (10 - (toplam % 10)) % 10

    return kontrol == digits[9]