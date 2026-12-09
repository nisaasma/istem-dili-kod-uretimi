def vkn_gecerli_mi(vkn: str) -> bool:
    """Validate a 10-digit Turkish corporate tax ID (VKN) using its check digit."""
    if not isinstance(vkn, str) or len(vkn) != 10 or not vkn.isascii() or not vkn.isdigit():
        return False

    total = 0
    for i in range(9):
        weight = 9 - i
        step1 = (int(vkn[i]) + weight) % 10
        if step1 == 0:
            step2 = 0
        else:
            step2 = (step1 * (2 ** weight)) % 9
            if step2 == 0:
                step2 = 9
        total += step2

    check_digit = (10 - (total % 10)) % 10
    return check_digit == int(vkn[9])
