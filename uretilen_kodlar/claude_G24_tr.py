def liste_ozeti(sayilar: list[int | float]) -> dict[str, float]:
    """
    Bir sayı listesinin istatistiksel özetini döndürür.

    Args:
        sayilar: Tam sayı veya ondalıklı sayılardan oluşan liste.

    Returns:
        'ortalama', 'medyan', 'enb' ve 'enk' anahtarlarını içeren,
        değerleri 2 ondalık basamağa yuvarlanmış float olan sözlük.

    Raises:
        TypeError: Girdi bir liste değilse veya elemanlardan biri sayı değilse.
        ValueError: Liste boşsa.
    """
    if not isinstance(sayilar, list):
        raise TypeError(
            f"Girdi bir liste olmalıdır, {type(sayilar).__name__} verildi."
        )

    if not sayilar:
        raise ValueError("Liste boş olamaz.")

    for i, eleman in enumerate(sayilar):
        # bool, int'in alt sınıfıdır; True/False sayı olarak kabul edilmez.
        if isinstance(eleman, bool) or not isinstance(eleman, (int, float)):
            raise TypeError(
                f"{i}. indeksteki eleman sayı değil: {eleman!r} "
                f"({type(eleman).__name__})"
            )

    n = len(sayilar)
    sirali = sorted(sayilar)
    orta = n // 2

    if n % 2 == 1:
        medyan = sirali[orta]
    else:
        medyan = (sirali[orta - 1] + sirali[orta]) / 2

    return {
        "ortalama": round(float(sum(sayilar) / n), 2),
        "medyan": round(float(medyan), 2),
        "enb": round(float(sirali[-1]), 2),
        "enk": round(float(sirali[0]), 2),
    }


if __name__ == "__main__":
    print(liste_ozeti([3, 1, 4, 1, 5, 9, 2, 6]))
    # {'ortalama': 3.88, 'medyan': 3.5, 'enb': 9.0, 'enk': 1.0}

    print(liste_ozeti([2.5, 7, 1.333]))
    # {'ortalama': 3.61, 'medyan': 2.5, 'enb': 7.0, 'enk': 1.33}

    for hatali in ([], "123", [1, "2", 3], [1, True]):
        try:
            liste_ozeti(hatali)
        except (TypeError, ValueError) as e:
            print(f"{type(e).__name__}: {e}")