from __future__ import annotations  # lets the "str | None" hint work on Python < 3.10

import re

# Characters people often put between the digits: spaces, hyphens, parentheses (and dots/slashes)
_AYIRICI = re.compile(r"[\s\-()./]")
# Turkish mobile numbers without the country code: 5XX XXX XX XX
_CEP_GOVDE = re.compile(r"5[0-9]{9}")


def cep_telefonu_normalize(numara: str) -> str | None:
    """
    Converts a Turkish mobile number to the +905XXXXXXXXX format.
    Returns None if the input is not a valid Turkish mobile number.

    Accepted examples:
        "0532 123 45 67", "532-123-45-67", "(0532) 123 45 67",
        "+90 532 123 45 67", "+90 (532) 123-45-67", "0090 532 123 45 67",
        "90 532 123 45 67", "+90 0532 123 45 67"
    """
    if not isinstance(numara, str):
        return None

    s = _AYIRICI.sub("", numara)

    # Remove the country code
    if s.startswith("+"):
        if not s.startswith("+90"):
            return None              # another country's code
        govde = s[3:]
    elif s.startswith("0090"):
        govde = s[4:]
    elif len(s) == 12 and s.startswith("90"):
        govde = s[2:]
    else:
        govde = s

    # Remove the leading zero (trunk prefix)
    if len(govde) == 11 and govde.startswith("0"):
        govde = govde[1:]

    # What's left must be 10 ASCII digits starting with 5
    if not _CEP_GOVDE.fullmatch(govde):
        return None

    return "+90" + govde