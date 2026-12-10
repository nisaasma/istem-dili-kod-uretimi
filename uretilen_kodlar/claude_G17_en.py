import math


def euclidean_distance(p1: tuple[float, float], p2: tuple[float, float]) -> float:
    """Return the Euclidean distance between p1 and p2, rounded to 2 decimal places.

    Raises:
        TypeError: If either point is not a tuple of length 2 containing numbers.
    """
    for point in (p1, p2):
        if not isinstance(point, tuple) or len(point) != 2:
            raise TypeError("Each point must be a tuple of length 2.")
        for coord in point:
            # bool is a subclass of int, but True/False aren't meaningful coordinates
            if isinstance(coord, bool) or not isinstance(coord, (int, float)):
                raise TypeError("Point coordinates must be numbers (int or float).")

    return round(math.hypot(p2[0] - p1[0], p2[1] - p1[1]), 2)