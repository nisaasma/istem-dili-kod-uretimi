import re


def cep_telefonu_normalize(numara: str) -> str | None:
    """
    Convert a Turkish mobile phone number to '+905XXXXXXXXX' format.
    Returns None if the input is not a valid Turkish mobile number.
    """
    if not isinstance(numara, str):
        return None

    cleaned = numara.strip()
    if not cleaned:
        return None

    # Allow only digits, spaces, hyphens, parentheses, and at most one leading '+'
    if not re.fullmatch(r"\+?[\d\s\-()]+", cleaned):
        return None

    # Ensure parentheses are balanced if present
    if cleaned.count("(") != cleaned.count(")"):
        return None
    if "(" in cleaned and cleaned.find(")") < cleaned.find("("):
        return None

    has_plus = cleaned.startswith("+")
    digits = re.sub(r"\D", "", cleaned)

    if has_plus:
        # Must be international Turkish format: +90 followed by 10-digit mobile number (5XXXXXXXXX)
        if len(digits) == 12 and digits.startswith("905"):
            subscriber = digits[2:]
        else:
            return None
    else:
        if len(digits) == 10 and digits.startswith("5"):
            # Local 10-digit format without leading 0: 5XXXXXXXXX
            subscriber = digits
        elif len(digits) == 11 and digits.startswith("05"):
            # National format with leading 0: 05XXXXXXXXX
            subscriber = digits[1:]
        elif len(digits) == 12 and digits.startswith("905"):
            # Country code without '+': 905XXXXXXXXX
            subscriber = digits[2:]
        elif len(digits) == 14 and digits.startswith("00905"):
            # International dialing prefix '0090': 00905XXXXXXXXX
            subscriber = digits[4:]
        else:
            return None

    # Turkish mobile numbers are 10 digits starting with '5'
    if not re.fullmatch(r"5\d{9}", subscriber):
        return None

    return f"+90{subscriber}"
