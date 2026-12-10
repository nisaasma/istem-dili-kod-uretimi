def tr_iban_gecerli_mi(iban: str) -> bool:
    iban = iban.replace(" ", "").upper()

    # Turkish IBAN must contain exactly 26 characters.
    if len(iban) != 26:
        return False

    # Turkish IBAN must start with TR.
    if not iban.startswith("TR"):
        return False

    # Check that all remaining characters are digits.
    if not iban[2:].isdigit():
        return False

    # Move the first four characters to the end.
    iban = iban[4:] + iban[:4]

    # Convert letters to numbers (A=10, B=11, ..., Z=35).
    numeric_iban = ""
    for char in iban:
        if char.isalpha():
            numeric_iban += str(ord(char) - ord("A") + 10)
        else:
            numeric_iban += char

    # IBAN is valid if the modulo 97 remainder is 1.
    return int(numeric_iban) % 97 == 1