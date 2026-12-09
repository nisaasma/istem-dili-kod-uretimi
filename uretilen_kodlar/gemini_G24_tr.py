from statistics import median


def liste_ozeti(sayilar: list[int | float]) -> dict[str, float]:
    """Sayı listesinden 'ortalama', 'medyan', 'enb' ve 'enk' değerlerini hesaplar.

    Tüm değerler 2 ondalık basamağa yuvarlanmış float olarak döndürülür.
    """
    if not isinstance(sayilar, list):
        raise TypeError("Girdi bir liste (list) olmalıdır.")

    if len(sayilar) == 0:
        raise ValueError("Liste boş olamaz.")

    for eleman in sayilar:
        # Python'da bool sınıfı int'in alt sınıfıdır; True/False sayı sayılmamalıdır.
        if isinstance(eleman, bool) or not isinstance(eleman, (int, float)):
            raise TypeError("Liste elemanları yalnızca int veya float olmalıdır.")

    ortalama = sum(sayilar) / len(sayilar)
    medyan_degeri = median(sayilar)
    enb = max(sayilar)
    enk = min(sayilar)

    return {
        "ortalama": round(float(ortalama), 2),
        "medyan": round(float(medyan_degeri), 2),
        "enb": round(float(enb), 2),
        "enk": round(float(enk), 2),
    }
