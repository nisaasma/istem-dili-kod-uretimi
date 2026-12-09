import math


def euclidean_distance(p1: tuple[float, float], p2: tuple[float, float]) -> float:
    for point in (p1, p2):
        if (
            not isinstance(point, tuple)
            or len(point) != 2
            or not all(isinstance(coord, (int, float)) and not isinstance(coord, bool) for coord in point)
        ):
            raise TypeError("Her nokta sayı (int veya float) içeren 2 elemanlı bir tuple olmalıdır.")

    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    distance = math.hypot(dx, dy)
    return round(distance, 2)
