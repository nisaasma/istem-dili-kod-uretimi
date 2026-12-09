def tr_iban_gecerli_mi(iban: str) -> bool:
    """Validate a Turkish IBAN (26 characters, starting with TR, Mod 97-10)."""
    if not isinstance(iban, str):
        return False

    # Remove all whitespace and normalize to uppercase
    cleaned = "".join(iban.split()).upper()

    # Turkish IBAN must be exactly 26 characters: TR (2) + check (2) + BBAN (22)
    if len(cleaned) != 26:
        return False

    if not cleaned.startswith("TR"):
        return False

    check_digits = cleaned[2:4]
    bank_code = cleaned[4:9]
    reserved_digit = cleaned[9:10]
    account_number = cleaned[10:26]

    if not (check_digits.isdigit() and bank_code.isdigit() and reserved_digit.isdigit()):
        return False

    if not account_number.isalnum():
        return False

    # ISO 13616 / ISO 7064 Mod 97-10 check:
    # Move the first 4 characters to the end
    rearranged = cleaned[4:] + cleaned[:4]

    # Convert letters A-Z to 10-35
    numeric_chars = []
    for ch in rearranged:
        if ch.isdigit():
            numeric_chars.append(ch)
        elif "A" <= ch <= "Z":
            numeric_chars.append(str(ord(ch) - ord("A") + 10))
        else:
            return False

    return int("".join(numeric_chars)) % 97 == 1
