import re


def cep_telefonu_normalize(numara: str) -> str | None:
    """
    Türkiye cep telefonu numarasını '+905XXXXXXXXX' biçimine dönüştürür.
    Geçersiz numaralar için None döndürür.
    """
    if not isinstance(numara, str) or not numara.strip():
        return None

    temiz = numara.strip()

    # Sadece izin verilen karakterlerin bulunduğunu kontrol et
    if not re.fullmatch(r"[+\d\s().-]+", temiz):
        return None

    # '+' varsa yalnızca en başta olabilir
    if "+" in temiz and not temiz.startswith("+"):
        return None

    rakamlar = re.sub(r"\D", "", temiz)

    # Ülke kodu öneklerini ayıkla: 0090 veya 90
    if temiz.startswith("+"):
        if not rakamlar.startswith("90"):
            return None
        ulusal = rakamlar[2:]
    elif rakamlar.startswith("0090"):
        ulusal = rakamlar[4:]
    elif rakamlar.startswith("90") and len(rakamlar) >= 12:
        ulusal = rakamlar[2:]
    else:
        ulusal = rakamlar

    # Başında tek bir '0' varsa kaldır (ör. 05321234567 -> 5321234567)
    if ulusal.startswith("0"):
        ulusal = ulusal[1:]

    # Türkiye cep telefonu numaraları '5' ile başlayan 10 haneden oluşur
    if len(ulusal) != 10 or not ulusal.startswith("5"):
        return None

    return f"+90{ulusal}"
