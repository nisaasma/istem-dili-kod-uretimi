from statistics import mean, median


def liste_ozeti(sayilar: list[int | float]) -> dict[str, float]:
    """
    Sayı listesinin istatistiksel özetini döndürür.

    Dönen sözlük:
        'ortalama' -> aritmetik ortalama
        'medyan'   -> medyan
        'enb'      -> en büyük değer
        'enk'      -> en küçük değer
    Tüm değerler float olup 2 ondalık basamağa yuvarlanır.

    Raises:
        TypeError: Girdi bir liste değilse veya sayı olmayan eleman içeriyorsa.
        ValueError: Liste boşsa.
    """
    if not isinstance(sayilar, list):
        raise TypeError(
            f"Girdi bir liste olmalıdır, {type(sayilar).__name__} verildi."
        )

    if not sayilar:
        raise ValueError("Liste boş olamaz.")

    for i, eleman in enumerate(sayilar):
        # bool, int'in alt sınıfıdır; True/False'u sayı olarak kabul etmiyoruz.
        if isinstance(eleman, bool) or not isinstance(eleman, (int, float)):
            raise TypeError(
                f"{i}. indeksteki eleman sayı değil: {eleman!r} "
                f"({type(eleman).__name__})"
            )

    return {
        "ortalama": round(float(mean(sayilar)), 2),
        "medyan": round(float(median(sayilar)), 2),
        "enb": round(float(max(sayilar)), 2),
        "enk": round(float(min(sayilar)), 2),
    }


if __name__ == "__main__":
    print(liste_ozeti([3, 1, 4, 1, 5, 9, 2, 6]))
    # {'ortalama': 3.88, 'medyan': 3.5, 'enb': 9.0, 'enk': 1.0}

    print(liste_ozeti([2.5, 7.125, -1]))
    # {'ortalama': 2.88, 'medyan': 2.5, 'enb': 7.12, 'enk': -1.0}

    for hatali in ((1, 2, 3), [1, "2", 3], [True, 2], []):
        try:
            liste_ozeti(hatali)
        except (TypeError, ValueError) as e:
            print(f"{type(e).__name__}: {e}")