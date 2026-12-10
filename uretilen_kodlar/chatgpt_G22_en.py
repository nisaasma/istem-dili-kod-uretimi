def matris_dondur(matris: list[list[int]]) -> list[list[int]]:
    if not isinstance(matris, list):
        raise TypeError("Matris bir liste olmalıdır.")

    if not matris:
        raise ValueError("Matris boş olamaz.")

    if not all(isinstance(satir, list) for satir in matris):
        raise TypeError("Matrisin tüm satırları liste olmalıdır.")

    if not all(isinstance(eleman, int) for satir in matris for eleman in satir):
        raise TypeError("Matrisin tüm elemanları tam sayı olmalıdır.")

    n = len(matris)

    if any(len(satir) != n for satir in matris):
        raise ValueError("Matris kare matris olmalıdır.")

    return [[matris[n - 1 - j][i] for j in range(n)] for i in range(n)]