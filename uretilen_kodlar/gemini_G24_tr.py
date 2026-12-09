import statistics


def liste_ozeti(sayilar: list[int | float]) -> dict[str, float]:
    """Sayı listesi için ortalama, medyan, en büyük ve en küçük değerleri döndürür."""
    if not isinstance(sayilar, list):
        raise TypeError("Girdi bir liste olmalıdır.")

    # Python'da bool türü int'ten türediği için özellikle hariç tutulur.
    if not all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in sayilar):
        raise TypeError("Liste elemanlarının tamamı sayı (int veya float) olmalıdır.")

    if not sayilar:
        raise ValueError("Liste boş olamaz.")

    return {
        "ortalama": round(float(statistics.mean(sayilar)), 2),
        "medyan": round(float(statistics.median(sayilar)), 2),
        "enb": round(float(max(sayilar)), 2),
        "enk": round(float(min(sayilar)), 2),
    }
