def tc_kimlik_gecerli_mi(tc: str) -> bool:
    # Tür kontrolü
    if not isinstance(tc, str):
        return False

    # 11 haneli olmalı ve yalnızca ASCII rakamlardan oluşmalı
    # (isdigit() tek başına '²' gibi Unicode rakamlarını da kabul ettiği için isascii() ile birlikte kullanılır)
    if len(tc) != 11 or not (tc.isascii() and tc.isdigit()):
        return False

    # İlk hane 0 olamaz
    if tc[0] == "0":
        return False

    d = [int(c) for c in tc]

    # 1, 3, 5, 7, 9. hanelerin toplamı ile 2, 4, 6, 8. hanelerin toplamı
    tek_toplam = d[0] + d[2] + d[4] + d[6] + d[8]
    cift_toplam = d[1] + d[3] + d[5] + d[7]

    # 10. hane kuralı
    if (tek_toplam * 7 - cift_toplam) % 10 != d[9]:
        return False

    # 11. hane kuralı: ilk 10 hanenin toplamının birler basamağı
    if sum(d[:10]) % 10 != d[10]:
        return False

    return True