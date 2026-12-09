def tc_kimlik_gecerli_mi(tc: str) -> bool:
    # 11 haneli ve yalnızca rakamlardan oluşmalı; ilk hane 0 olamaz
    if not (isinstance(tc, str) and len(tc) == 11 and tc.isdigit() and tc[0] != "0"):
        return False

    digits = [int(ch) for ch in tc]

    # 10. hane kontrolü:
    # (1, 3, 5, 7, 9. hanelerin toplamı * 7 - 2, 4, 6, 8. hanelerin toplamı) mod 10
    odd_sum = digits[0] + digits[2] + digits[4] + digits[6] + digits[8]
    even_sum = digits[1] + digits[3] + digits[5] + digits[7]
    tenth_digit = ((odd_sum * 7) - even_sum) % 10

    if digits[9] != tenth_digit:
        return False

    # 11. hane kontrolü:
    # İlk 10 hanenin toplamının mod 10'u
    eleventh_digit = sum(digits[:10]) % 10

    return digits[10] == eleventh_digit
