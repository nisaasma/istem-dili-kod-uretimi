import re

_TR_IBAN_DESENI = re.compile(r"TR[0-9]{2}[0-9]{5}[0-9][0-9A-Z]{16}")


def tr_iban_gecerli_mi(iban: str) -> bool:
    if not isinstance(iban, str):
        return False

    # Remove spaces and accept lowercase input
    temiz = iban.replace(" ", "").upper()

    # Turkish IBAN: 26 characters.
    # TR + 2 check digits + 5-digit bank code + 1 reserve digit + 16-character account number
    if len(temiz) != 26 or not _TR_IBAN_DESENI.fullmatch(temiz):
        return False

    # ISO 13616 / ISO 7064 MOD 97-10 check
    duzenli = temiz[4:] + temiz[:4]
    sayisal = "".join(str(int(ch, 36)) for ch in duzenli)  # A=10, B=11, ..., Z=35
    return int(sayisal) % 97 == 1