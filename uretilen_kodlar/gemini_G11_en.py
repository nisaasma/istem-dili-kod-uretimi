def flatten(items: list) -> list:
    if not isinstance(items, list):
        raise TypeError("Expected a list")

    result: list = []

    def _collect(current: list) -> None:
        for element in current:
            if isinstance(element, list):
                _collect(element)
            else:
                result.append(element)

    _collect(items)
    return result
