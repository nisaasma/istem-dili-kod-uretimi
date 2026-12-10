import math
from numbers import Real


def euclidean_distance(p1: tuple[float, float], p2: tuple[float, float]) -> float:
    """İki nokta arasındaki Öklid mesafesini 2 ondalık basamağa yuvarlayarak döndürür.

    Raises:
        TypeError: p1 veya p2, iki sayıdan oluşan bir tuple değilse.
    """
    for name, point in (("p1", p1), ("p2", p2)):
        if not isinstance(point, tuple) or len(point) != 2:
            raise TypeError(f"{name} 2 elemanlı bir tuple olmalıdır, alınan: {point!r}")
        for coord in point:
            # bool, int'in alt sınıfı olduğu için ayrıca hariç tutulur
            if not isinstance(coord, Real) or isinstance(coord, bool):
                raise TypeError(
                    f"{name} yalnızca sayı içermelidir, geçersiz eleman: {coord!r}"
                )

    return round(math.hypot(p2[0] - p1[0], p2[1] - p1[1]), 2)