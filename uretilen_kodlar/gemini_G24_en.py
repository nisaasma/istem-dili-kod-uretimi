import statistics


def liste_ozeti(sayilar: list[int | float]) -> dict[str, float]:
    """Return a summary dictionary with mean, median, max, and min rounded to 2 decimals."""
    if not isinstance(sayilar, list):
        raise TypeError("Input must be a list of numbers.")

    if any(isinstance(x, bool) or not isinstance(x, (int, float)) for x in sayilar):
        raise TypeError("All elements in the list must be int or float (excluding bool).")

    if len(sayilar) == 0:
        raise ValueError("Input list cannot be empty.")

    return {
        "ortalama": round(float(statistics.mean(sayilar)), 2),
        "medyan": round(float(statistics.median(sayilar)), 2),
        "enb": round(float(max(sayilar)), 2),
        "enk": round(float(min(sayilar)), 2),
    }
