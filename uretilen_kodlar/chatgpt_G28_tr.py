import re

def cep_telefonu_normalize(numara: str) -> str | None:
    if not isinstance(numara, str):
        return None

    # Boşluk, tire ve parantezleri kaldır.
    numara = re.sub(r"[\s\-()]", "", numara)

    # Yalnızca rakam ve isteğe bağlı baştaki + kabul edilir.
    if not re.fullmatch(r"\+?\d+", numara):
        return None

    # Ülke kodunu ve baştaki sıfırı normalize et.
    if numara.startswith("+90"):
        numara = numara[3:]
    elif numara.startswith("90"):
        numara = numara[2:]

    if numara.startswith("0"):
        numara = numara[1:]

    # Türkiye cep telefonu numaraları 5 ile başlamalı
    # ve toplam 10 haneli olmalıdır.
    if not re.fullmatch(r"5\d{9}", numara):
        return None

    return "+90" + numara