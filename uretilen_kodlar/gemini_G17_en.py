import math


def euclidean_distance(p1: tuple[float, float], p2: tuple[float, float]) -> float:
    """Return the Euclidean distance between two 2D points rounded to 2 decimal places."""
    for point in (p1, p2):
        if (
            not isinstance(point, tuple)
            or len(point) != 2
            or not all(
                isinstance(coord, (int, float)) and not isinstance(coord, bool)
                for coord in point
            )
        ):
            raise TypeError("Points must be tuples of length 2 containing numbers.")

    x1, y1 = p1
    x2, y2 = p2
    distance = math.hypot(x2 - x1, y2 - y1)
    return round(distance, 2)
