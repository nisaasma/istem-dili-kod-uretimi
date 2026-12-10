def euclidean_distance(p1: tuple[float, float], p2: tuple[float, float]) -> float:
    if (not isinstance(p1, tuple) or len(p1) != 2 or
        not isinstance(p2, tuple) or len(p2) != 2):
        raise TypeError("Points must be tuples of length 2.")

    if not all(isinstance(x, (int, float)) for x in p1 + p2):
        raise TypeError("Tuple elements must be numbers.")

    distance = ((p2[0] - p1[0]) ** 2 + (p2[1] - p1[1]) ** 2) ** 0.5

    return round(distance, 2)