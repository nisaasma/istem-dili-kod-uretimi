import math

def euclidean_distance(p1: tuple[float, float], p2: tuple[float, float]) -> float:
    if (
        not isinstance(p1, tuple) or len(p1) != 2
        or not isinstance(p2, tuple) or len(p2) != 2
        or not all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in p1 + p2)
    ):
        raise TypeError("Noktalar, sayılardan oluşan 2 elemanlı tuple olmalıdır.")

    distance = math.sqrt((p2[0] - p1[0]) ** 2 + (p2[1] - p1[1]) ** 2)

    return round(distance, 2)