def liste_ozeti(sayilar: list[int | float]) -> dict[str, float]:
    if not isinstance(sayilar, list):
        raise TypeError("Girdi bir liste olmalıdır.")

    if not sayilar:
        raise ValueError("Liste boş olamaz.")

    if any(not isinstance(sayi, (int, float)) or isinstance(sayi, bool) for sayi in sayilar):
        raise TypeError("Listenin tüm elemanları sayı (int veya float) olmalıdır.")

    sirali = sorted(sayilar)
    uzunluk = len(sirali)

    ortalama = sum(sirali) / uzunluk

    if uzunluk % 2 == 0:
        medyan = (sirali[uzunluk // 2 - 1] + sirali[uzunluk // 2]) / 2
    else:
        medyan = sirali[uzunluk // 2]

    return {
        "ortalama": round(float(ortalama), 2),
        "medyan": round(float(medyan), 2),
        "enb": round(float(max(sirali)), 2),
        "enk": round(float(min(sirali)), 2)
    }