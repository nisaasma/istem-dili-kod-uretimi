import math


def euclidean_distance(p1: tuple[float, float], p2: tuple[float, float]) -> float:
    for point in (p1, p2):
        if not isinstance(point, tuple) or len(point) != 2:
            raise TypeError("Each point must be a tuple of length 2.")
        for coord in point:
            if isinstance(coord, bool) or not isinstance(coord, (int, float)):
                raise TypeError("Coordinates must be numbers (int or float).")

    dx = p1[0] - p2[0]
    dy = p1[1] - p2[1]
    distance = math.hypot(dx, dy)
    return round(distance, 2)
