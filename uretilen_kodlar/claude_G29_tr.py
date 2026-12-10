from decimal import Decimal, ROUND_HALF_UP


def tl_bicimlendir(tutar: float) -> str:
    # float hatalarından kaçınmak için Decimal'e çevir ve 2 basamağa yuvarla
    # (ör. 2.675 -> 2,68; Python'un varsayılan biçimlendirmesi 2,67 verirdi)
    d = Decimal(str(tutar)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    if d == 0:
        d = abs(d)  # -0.0 girdisinin "-0,00" olarak görünmesini engelle

    # Önce İngilizce biçimde oluştur: 1,234,567.89
    metin = f"{d:,.2f}"

    # Ayırıcıları değiştir: 1.234.567,89
    metin = metin.replace(",", "\x00").replace(".", ",").replace("\x00", ".")

    return f"{metin} ₺"