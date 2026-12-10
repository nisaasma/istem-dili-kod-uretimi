def vkn_gecerli_mi(vkn: str) -> bool:
    # Must be a string of exactly 10 ASCII digits
    if not isinstance(vkn, str) or len(vkn) != 10:
        return False
    if not (vkn.isascii() and vkn.isdigit()):
        return False

    digits = [int(c) for c in vkn]
    total = 0

    for i in range(9):
        tmp = (digits[i] + (9 - i)) % 10
        val = (tmp * (2 ** (9 - i))) % 9
        if tmp != 0 and val == 0:
            val = 9
        total += val

    check_digit = (10 - (total % 10)) % 10
    return check_digit == digits[9]