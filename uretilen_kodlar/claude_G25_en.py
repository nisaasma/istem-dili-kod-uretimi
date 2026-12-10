def tc_kimlik_gecerli_mi(tc: str) -> bool:
    # Must be a string of exactly 11 ASCII digits
    if not isinstance(tc, str) or len(tc) != 11:
        return False
    if not (tc.isascii() and tc.isdigit()):
        return False

    d = [int(c) for c in tc]

    # First digit cannot be 0
    if d[0] == 0:
        return False

    # 10th digit: ((d1+d3+d5+d7+d9) * 7 - (d2+d4+d6+d8)) mod 10
    odd_sum = d[0] + d[2] + d[4] + d[6] + d[8]
    even_sum = d[1] + d[3] + d[5] + d[7]
    if (odd_sum * 7 - even_sum) % 10 != d[9]:
        return False

    # 11th digit: (sum of first 10 digits) mod 10
    if sum(d[:10]) % 10 != d[10]:
        return False

    return True