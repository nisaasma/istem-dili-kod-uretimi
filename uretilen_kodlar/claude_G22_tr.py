def matris_dondur(matris: list[list[int]]) -> list[list[int]]:
    """
    N x N boyutundaki bir kare matrisi saat yönünde 90 derece döndürür
    ve yeni bir liste döndürür. Girdi matrisi değiştirilmez.

    Raises:
        TypeError: Girdi liste değilse, satırlardan biri liste değilse
                   veya elemanlardan biri tam sayı değilse.
        ValueError: Matris boşsa veya kare matris değilse.
    """
    # 1) Tür kontrolleri
    if not isinstance(matris, list):
        raise TypeError("Girdi bir liste olmalıdır.")

    for i, satir in enumerate(matris):
        if not isinstance(satir, list):
            raise TypeError(f"{i}. satır bir liste değil.")
        for j, eleman in enumerate(satir):
            # bool, int'in alt sınıfıdır; True/False'u tam sayı saymıyoruz.
            if not isinstance(eleman, int) or isinstance(eleman, bool):
                raise TypeError(
                    f"[{i}][{j}] konumundaki eleman tam sayı değil: {eleman!r}"
                )

    # 2) Boyut kontrolleri
    n = len(matris)
    if n == 0:
        raise ValueError("Matris boş olamaz.")

    for i, satir in enumerate(matris):
        if len(satir) != n:
            raise ValueError(
                f"Matris kare değil: {n} satır var ama {i}. satırda "
                f"{len(satir)} eleman var."
            )

    # 3) Döndürme: yeni[i][j] = eski[n - 1 - j][i]
    return [[matris[n - 1 - j][i] for j in range(n)] for i in range(n)]