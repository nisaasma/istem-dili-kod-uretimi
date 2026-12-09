import re


def tr_iban_gecerli_mi(iban: str) -> bool:
    """Validate a Turkish IBAN using structure and ISO 7064 Mod-97-10 checksum."""
    if not isinstance(iban, str):
        return False

    # Remove spaces and normalize to uppercase
    cleaned = iban.replace(" ", "").upper()

    # Turkish IBANs are 26 characters: 'TR' + 2 check digits + 22 BBAN characters
    if not re.fullmatch(r"TR\d{2}[0-9A-Z]{22}", cleaned):
        return False

    # Move the first 4 characters to the end
    rearranged = cleaned[4:] + cleaned[:4]

    # Convert letters A-Z to numbers 10-35
    numeric_str = "".join(
        str(ord(ch) - 55) if ch.isalpha() else ch for ch in rearranged
    )

    # Valid IBANs have a remainder of 1 modulo 97
    return int(numeric_str) % 97 == 1
