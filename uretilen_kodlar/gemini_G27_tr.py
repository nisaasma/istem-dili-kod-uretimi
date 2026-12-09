def vkn_gecerli_mi(vkn: str) -> bool:
    """10 haneli Türk Vergi Kimlik Numarasının (VKN) kontrol hanesini doğrular."""
    if not isinstance(vkn, str) or len(vkn) != 10 or not vkn.isdigit():
        return False

    toplam = 0
    for i in range(9):
        basamak = int(vkn[i])
        gecici = (basamak + (9 - i)) % 10

        if gecici == 0:
            deger = 0
        else:
            carpim = (gecici * (2 ** (9 - i))) % 9
            deger = 9 if carpim == 0 else carpim

        toplam += deger

    kontrol_hanesi = (10 - (toplam % 10)) % 10
    return kontrol_hanesi == int(vkn[9])
