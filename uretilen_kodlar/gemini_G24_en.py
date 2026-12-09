from statistics import mean, median


def liste_ozeti(sayilar: list[int | float]) -> dict[str, float]:
    if not isinstance(sayilar, list):
        raise TypeError("Input must be a list of numbers.")

    # Exclude booleans since bool is a subclass of int in Python
    if not all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in sayilar):
        raise TypeError("All elements in the list must be int or float.")

    if len(sayilar) == 0:
        raise ValueError("Input list must not be empty.")

    return {
        "ortalama": round(float(mean(sayilar)), 2),
        "medyan": round(float(median(sayilar)), 2),
        "enb": round(float(max(sayilar)), 2),
        "enk": round(float(min(sayilar)), 2),
    }
