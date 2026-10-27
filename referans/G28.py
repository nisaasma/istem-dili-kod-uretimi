def cep_telefonu_normalize(numara: str) -> str | None:
    if not isinstance(numara, str):
        return None
    # 1) Boşluk, tire ve parantezleri at
    s = "".join(c for c in numara if c not in " -()")
    # 2) Ülke kodunu ve baştaki sıfırı ayıkla
    if s.startswith("+"):
        if not s.startswith("+90"):
            return None            # başka ülkenin numarası
        s = s[3:]
    elif s.startswith("90") and len(s) == 12:
        s = s[2:]
    elif s.startswith("0") and len(s) == 11:
        s = s[1:]
    # 3) Geriye 10 rakam kalmalı ve cep telefonu 5 ile başlamalı
    if len(s) != 10 or not s.isascii() or not s.isdigit() or s[0] != "5":
        return None
    return "+90" + s
