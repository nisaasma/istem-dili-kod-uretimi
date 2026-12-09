import re


def cep_telefonu_normalize(numara: str) -> str | None:
    if not isinstance(numara, str):
        return None

    # Remove surrounding whitespace and common formatting characters
    cleaned = re.sub(r"[\s\-()]+", "", numara.strip())
    if not cleaned:
        return None

    # Allow '+' only at the very beginning
    if "+" in cleaned and not cleaned.startswith("+"):
        return None
    if cleaned.count("+") > 1:
        return None

    has_plus = cleaned.startswith("+")
    digits_part = cleaned[1:] if has_plus else cleaned

    # Reject any non-digit characters (letters, extra symbols, etc.)
    if not digits_part.isdigit():
        return None

    if has_plus:
        # Must be +90 followed by a 10-digit Turkish mobile number (starts with 5)
        if not digits_part.startswith("90"):
            return None
        national = digits_part[2:]
    else:
        if len(digits_part) == 12 and digits_part.startswith("90"):
            national = digits_part[2:]
        elif len(digits_part) == 11 and digits_part.startswith("0"):
            national = digits_part[1:]
        elif len(digits_part) == 10:
            national = digits_part
        else:
            return None

    # Turkish mobile numbers are 10 digits starting with 5
    if len(national) != 10 or not national.startswith("5"):
        return None

    return f"+90{national}"
