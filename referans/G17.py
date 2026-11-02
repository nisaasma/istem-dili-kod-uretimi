def euclidean_distance(p1: tuple[float, float], p2: tuple[float, float]) -> float:
    if not (isinstance(p1, tuple) and isinstance(p2, tuple)):
        raise TypeError("Noktalar tuple olmalıdır.")
    if len(p1) != 2 or len(p2) != 2:
        raise TypeError("Noktalar 2 boyutlu olmalıdır.")
    if not (isinstance(p1[0], (int, float)) and isinstance(p1[1], (int, float)) and
            isinstance(p2[0], (int, float)) and isinstance(p2[1], (int, float))):
        raise TypeError("Koordinatlar sayı olmalıdır.")
    dist = ((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2) ** 0.5
    return round(dist, 2)