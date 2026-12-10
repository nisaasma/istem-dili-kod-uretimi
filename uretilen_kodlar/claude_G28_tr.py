import re

# Yalnızca rakam, boşluk, tire ve parantez; en başta isteğe bağlı tek bir "+".
# re.ASCII sayesinde \s yalnızca ASCII boşlukları kapsar.
_IZINLI_BICIM = re.compile(r"\+?[0-9\s()\-]+", flags=re.ASCII)


def cep_telefonu_normalize(numara: str) -> str | None:
    if not isinstance(numara, str):
        return None

    metin = numara.strip()
    if not _IZINLI_BICIM.fullmatch(metin):
        return None  # harf, nokta, ortada "+" vb. içeren girdiler

    uluslararasi = metin.startswith("+")
    rakamlar = re.sub(r"[^0-9]", "", metin)

    # 1) Ülke kodunu ayıkla
    if uluslararasi:
        if not rakamlar.startswith("90"):
            return None  # başka ülkenin numarası
        ulusal = rakamlar[2:]
    elif rakamlar.startswith("0090"):
        ulusal = rakamlar[4:]            # "0090 532 ..." biçimi
    elif len(rakamlar) == 12 and rakamlar.startswith("90"):
        ulusal = rakamlar[2:]            # "+" olmadan "90532..." biçimi
    else:
        ulusal = rakamlar

    # 2) Baştaki sıfırı (ulusal önek) at: "0532...", "+90 0532..." gibi
    if len(ulusal) == 11 and ulusal.startswith("0"):
        ulusal = ulusal[1:]

    # 3) Doğrula: 10 hane ve 5 ile başlamalı (sabit hatlar 2, 3, 4 ile başlar)
    if len(ulusal) != 10 or ulusal[0] != "5":
        return None

    return "+90" + ulusal