import re


def cep_telefonu_normalize(numara: str) -> str | None:
    """
    Türkiye cep telefonu numarasını "+905XXXXXXXXX" biçimine çevirir.
    Geçerli bir cep telefonu numarası değilse None döndürür.
    """
    if not isinstance(numara, str) or not numara.strip():
        return None

    temiz = numara.strip()

    # Yalnızca rakam, boşluk, tire, parantez ve en fazla başta tek bir '+' karakterine izin ver
    if not re.fullmatch(r"\+?[\d\s\-()]+", temiz):
        return None

    # '+' varsa yalnızca en başta bulunabilir
    if "+" in temiz and not temiz.startswith("+"):
        return None

    has_plus = temiz.startswith("+")
    rakamlar = re.sub(r"\D", "", temiz)

    # Uluslararası önek (0090, +90 veya 90) ve başındaki 0'ı ayıklayarak 10 haneli ulusal numaraya in
    if has_plus:
        if not rakamlar.startswith("90"):
            return None
        ulusal = rakamlar[2:]
    elif rakamlar.startswith("0090"):
        ulusal = rakamlar[4:]
    elif rakamlar.startswith("90") and len(rakamlar) >= 12:
        # "90" ülke koduyla başlayan 12 haneli (905XXXXXXXXX) veya 13 haneli (9005XXXXXXXXX) durumlar
        ulusal = rakamlar[2:]
    else:
        ulusal = rakamlar

    # Baştaki tek sıfırı kaldır (ör. 05321234567 -> 5321234567)
    if ulusal.startswith("0"):
        ulusal = ulusal[1:]

    # Türkiye mobil numaraları 5 ile başlayan tam 10 hanedir (5XX XXX XX XX)
    if len(ulusal) != 10 or not ulusal.startswith("5"):
        return None

    return f"+90{ulusal}"
