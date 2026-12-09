def tc_kimlik_gecerli_mi(tc: str) -> bool:
    if not isinstance(tc, str) or len(tc) != 11 or not (tc.isascii() and tc.isdigit()):
        return False

    if tc[0] == "0":
        return False

    digits = [int(ch) for ch in tc]

    # 10th digit (index 9): ((sum of 1st, 3rd, 5th, 7th, 9th) * 7 - (sum of 2nd, 4th, 6th, 8th)) % 10
    odd_positions_sum = sum(digits[0:9:2])
    even_positions_sum = sum(digits[1:8:2])
    tenth_digit = (odd_positions_sum * 7 - even_positions_sum) % 10

    if tenth_digit != digits[9]:
        return False

    # 11th digit (index 10): (sum of first 10 digits) % 10
    eleventh_digit = sum(digits[:10]) % 10

    return eleventh_digit == digits[10]
