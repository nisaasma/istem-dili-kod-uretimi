import math


def _validate_point(point: object, name: str) -> tuple[float, float]:
    if not isinstance(point, tuple) or len(point) != 2:
        raise TypeError(f"{name} must be a 2-element tuple of numbers.")
    x, y = point
    # Python'da bool, int'in alt sınıfıdır; gerçek sayı tiplerini kontrol ediyoruz.
    if isinstance(x, bool) or isinstance(y, bool) or not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
        raise TypeError(f"{name} elements must be int or float (not bool or other types).")
    if math.isnan(x) or math.isnan(y) or math.isinf(x) or math.isinf(y):
        raise TypeError(f"{name} elements must be finite numbers.")
    return float(x), float(y)


def euclidean_distance(p1: tuple[float, float], p2: tuple[float, float]) -> float:
    x1, y1 = _validate_point(p1, "p1")
    x2, y2 = _validate_point(p2, "p2")
    distance = math.hypot(x2 - x1, y2 - y1)
    return round(distance, 2)
