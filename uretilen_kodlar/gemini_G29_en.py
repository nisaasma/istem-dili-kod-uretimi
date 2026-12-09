def tl_bicimlendir(tutar: float) -> str:
    if tutar < 0:
        raise ValueError("Tutar sıfır veya pozitif olmalıdır.")

    # Format with 2 decimal places using standard dot decimal and comma thousands first
    standart = f"{tutar:,.2f}"
    tam_kisim, kurus_kisim = standart.split(".")

    # Swap comma thousands separator to dot (Turkish format)
    tr_tam_kisim = tam_kisim.replace(",", ".")

    return f"{tr_tam_kisim},{kurus_kisim} ₺"
