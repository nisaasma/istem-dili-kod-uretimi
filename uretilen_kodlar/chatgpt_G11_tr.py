def flatten(items: list) -> list:
    if not isinstance(items, list):
        raise TypeError("Girdi bir liste olmalıdır.")

    result = []

    for item in items:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)

    return result