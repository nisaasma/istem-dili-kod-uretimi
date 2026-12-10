def tc_kimlik_gecerli_mi(tc: str) -> bool:
    if not isinstance(tc, str) or len(tc) != 11:
        return False

    if not tc.isdigit():
        return False

    if tc[0] == '0':
        return False

    digits = [int(d) for d in tc]

    # 10th digit check
    toplam_tek = digits[0] + digits[2] + digits[4] + digits[6] + digits[8]
    toplam_cift = digits[1] + digits[3] + digits[5] + digits[7]

    if (toplam_tek * 7 - toplam_cift) % 10 != digits[9]:
        return False

    # 11th digit check
    if sum(digits[:10]) % 10 != digits[10]:
        return False

    return True