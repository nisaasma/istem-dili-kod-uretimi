def tc_kimlik_gecerli_mi(tc: str) -> bool:
    # 1) 11 haneli olmalı ve yalnızca rakam içermeli
    if not isinstance(tc, str) or len(tc) != 11 or not tc.isascii() or not tc.isdigit():
        return False
    # 2) İlk hane 0 olamaz
    if tc[0] == "0":
        return False
    h = [int(c) for c in tc]
    # 3) 10. hane = ((1,3,5,7,9. haneler) * 7 - (2,4,6,8. haneler)) mod 10
    if ((h[0] + h[2] + h[4] + h[6] + h[8]) * 7 - (h[1] + h[3] + h[5] + h[7])) % 10 != h[9]:
        return False
    # 4) 11. hane = ilk 10 hanenin toplamı mod 10
    return sum(h[:10]) % 10 == h[10]
