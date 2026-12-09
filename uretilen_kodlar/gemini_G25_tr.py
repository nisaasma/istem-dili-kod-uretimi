def tc_kimlik_gecerli_mi(tc: str) -> bool:
    if not isinstance(tc, str) or len(tc) != 11 or not tc.isdigit():
        return False

    if tc[0] == "0":
        return False

    digits = [int(ch) for ch in tc]

    # 1., 3., 5., 7. ve 9. hanelerin toplamının 7 katından,
    # 2., 4., 6. ve 8. hanelerin toplamı çıkarılır; mod 10, 10. haneyi verir.
    tek_toplam = sum(digits[0:9:2])
    cift_toplam = sum(digits[1:8:2])
    onuncu_hane = ((tek_toplam * 7) - cift_toplam) % 10

    if digits[9] != onuncu_hane:
        return False

    # İlk 10 hanenin toplamının mod 10'u, 11. haneyi verir.
    on_birinci_hane = sum(digits[:10]) % 10

    return digits[10] == on_birinci_hane
