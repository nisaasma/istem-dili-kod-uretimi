def matris_dondur(matris: list[list[int]]) -> list[list[int]]:
    if not isinstance(matris, list):
        raise TypeError("Girdi bir liste olmalıdır.")

    if len(matris) == 0:
        raise ValueError("Matris boş olamaz.")

    n = len(matris)

    for satir in matris:
        if not isinstance(satir, list):
            raise TypeError("Matrisin her satırı bir liste olmalıdır.")
        if len(satir) != n:
            raise ValueError("Matris kare (N x N) olmalıdır.")
        for eleman in satir:
            # Python'da bool, int'in alt sınıfıdır (isinstance(True, int) == True);
            # boolean değerleri tam sayı saymamak için ayrıca kontrol edilir.
            if isinstance(eleman, bool) or not isinstance(eleman, int):
                raise TypeError("Matris elemanları tam sayı olmalıdır.")

    # Saat yönünde 90 derece döndürme: yeni[j][n - 1 - i] = matris[i][j]
    return [
        [matris[n - 1 - j][i] for j in range(n)]
        for i in range(n)
    ]
