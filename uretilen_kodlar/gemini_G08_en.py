from itertools import groupby


def compress(text: str) -> str:
    """Compress a string by replacing consecutive identical characters with <char><count>."""
    if not isinstance(text, str):
        raise TypeError(f"Expected str, got {type(text).__name__}")

    if not text:
        return ""

    return "".join(f"{char}{sum(1 for _ in group)}" for char, group in groupby(text))
