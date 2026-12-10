import re

def cep_telefonu_normalize(numara: str) -> str | None:
    # Boşluk, tire ve parantezleri kaldır
    temiz = re.sub(r"[\s\-()]", "", numara)

    # Yalnızca rakam ve isteğe bağlı + işaretine izin ver
    if not re.fullmatch(r"\+?\d+", temiz):
        return None

    # Uluslararası format: +90XXXXXXXXXX
    if temiz.startswith("+"):
        if not temiz.startswith("+90"):
            return None
        temiz = temiz[1:]

    # Ülke kodu olmadan: 05XXXXXXXXX veya 5XXXXXXXXX
    if temiz.startswith("0090"):
        temiz = temiz[2:]
    elif temiz.startswith("0"):
        temiz = "90" + temiz[1:]
    elif temiz.startswith("5"):
        temiz = "90" + temiz

    # Türkiye ülke kodunu ve 10 haneli mobil numarayı doğrula
    if not re.fullmatch(r"905\d{9}", temiz):
        return None

    return "+" + temiz