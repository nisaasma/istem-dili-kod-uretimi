def matris_dondur(matris: list[list[int]]) -> list[list[int]]:
    """
    Rotate an N x N matrix of integers 90 degrees clockwise.

    Returns a new list; the input matrix is not modified.

    Raises:
        TypeError: if the input is not a list, a row is not a list,
                   or any element is not an integer.
        ValueError: if the matrix is empty or not square.
    """
    # Type checks
    if not isinstance(matris, list):
        raise TypeError("Input must be a list.")

    for i, satir in enumerate(matris):
        if not isinstance(satir, list):
            raise TypeError(f"Row {i} is not a list.")
        for j, eleman in enumerate(satir):
            # bool is a subclass of int, so it is excluded explicitly
            if not isinstance(eleman, int) or isinstance(eleman, bool):
                raise TypeError(f"Element at ({i}, {j}) is not an integer.")

    # Shape checks
    n = len(matris)
    if n == 0:
        raise ValueError("Matrix must not be empty.")

    for i, satir in enumerate(matris):
        if len(satir) != n:
            raise ValueError(
                f"Matrix is not square: row {i} has {len(satir)} elements, expected {n}."
            )

    # Clockwise rotation: new[i][j] = old[n - 1 - j][i]
    return [[matris[n - 1 - j][i] for j in range(n)] for i in range(n)]