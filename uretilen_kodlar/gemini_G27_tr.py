def vkn_gecerli_mi(vkn: str) -> bool:
    """
    10 haneli Vergi Kimlik Numarasının (VKN) matematiksel kontrol hanesini
    (son rakam) doğrulayarak geçerli olup olmadığını döndürür.
    """
    if not isinstance(vkn, str) or len(vkn) != 10 or not vkn.isdigit():
        return False

    toplam = 0
    for i in range(9):
        rakam = int(vkn[i])
        carpan_indeksi = 9 - i
        gecici = (rakam + carpan_indeksi) % 10

        if gecici != 0:
            deger = (gecici * (2 ** carpan_indeksi)) % 9
            if deger == 0:
                deger = 9
        else:
            deger = 0

        toplam += deger

    kontrol_hanesi = (10 - (toplam % 10)) % 10
    return kontrol_hanesi == int(vkn[9])
