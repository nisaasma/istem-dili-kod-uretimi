def tl_bicimlendir(tutar: float) -> str:
    # Önce İngilizce biçimde yaz (1,234,567.89), sonra ayırıcıları değiştir:
    # binlik ayırıcı nokta, ondalık ayırıcı virgül olmalı (1.234.567,89)
    ingilizce = f"{tutar:,.2f}"
    turkce = ingilizce.replace(",", "#").replace(".", ",").replace("#", ".")
    return f"{turkce} ₺"
