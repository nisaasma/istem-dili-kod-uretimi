def matris_dondur(matris: list[list[int]]) -> list[list[int]]:
    if not isinstance(matris, list):
        raise TypeError("Matris bir liste olmalıdır.")

    if len(matris) == 0:
        raise ValueError("Matris boş olamaz.")

    n = len(matris)

    for satir in matris:
        if not isinstance(satir, list):
            raise TypeError("Matrisin her satırı bir liste olmalıdır.")
        if len(satir) != n:
            raise ValueError("Matris kare (N x N) olmalıdır.")
        for eleman in satir:
            # bool is a subclass of int in Python, so exclude bool explicitly
            if isinstance(eleman, bool) or not isinstance(eleman, int):
                raise TypeError("Matris elemanları tam sayı (int) olmalıdır.")

    return [[matris[n - 1 - j][i] for j in range(n)] for i in range(n)]
