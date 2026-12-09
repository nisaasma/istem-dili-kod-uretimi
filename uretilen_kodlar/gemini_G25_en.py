def tc_kimlik_gecerli_mi(tc: str) -> bool:
  """Validate a Turkish national identification number (TC Kimlik No)."""
  if not isinstance(tc, str) or len(tc) != 11 or not tc.isdigit():
    return False

  if tc[0] == "0":
    return False

  digits = [int(ch) for ch in tc]

  # 10th digit: ((sum of 1st, 3rd, 5th, 7th, 9th) * 7 - sum of 2nd, 4th, 6th, 8th) mod 10
  odd_sum = sum(digits[0:9:2])
  even_sum = sum(digits[1:8:2])
  tenth_digit = ((odd_sum * 7) - even_sum) % 10

  if digits[9] != tenth_digit:
    return False

  # 11th digit: (sum of first 10 digits) mod 10
  eleventh_digit = sum(digits[:10]) % 10

  return digits[10] == eleventh_digit
