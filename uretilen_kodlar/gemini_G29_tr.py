def tl_bicimlendir(tutar: float) -> str:
    if tutar < 0:
        raise ValueError("Tutar sıfır veya pozitif olmalıdır.")

    # Ondalık ve tam kısmı iki basamak kesinlikle yuvarlayarak ayır
    ondalikli_str = f"{tutar:.2f}"
    tam_kisim, ondalik_kisim = ondalikli_str.split(".")

    # Tam kısımda binlik ayırıcı olarak nokta (.) kullan
    binlik_tam_kisim = f"{int(tam_kisim):,}".replace(",", ".")

    # Ondalık kısımda virgül (,) kullan ve sonuna boşluk + ₺ ekle
    return f"{binlik_tam_kisim},{ondalik_kisim} ₺"
