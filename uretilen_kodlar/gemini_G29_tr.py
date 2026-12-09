def tl_bicimlendir(tutar: float) -> str:
    if tutar < 0:
        raise ValueError("Tutar sıfır veya pozitif olmalıdır.")

    # İki ondalık basamağa yuvarla ve standart biçimlendir (ör. "1234567.89")
    ham = f"{tutar:.2f}"
    tam_kisim, ondalik_kisim = ham.split(".")

    # Binlik ayırıcı olarak nokta ekle
    tam_kisim_noktali = ".".join(
        tam_kisim[max(i - 3, 0) : i]
        for i in range(len(tam_kisim), 0, -3)
    )

    return f"{tam_kisim_noktali},{ondalik_kisim} ₺"
