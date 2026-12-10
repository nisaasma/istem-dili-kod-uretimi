def remove_duplicates(items: list) -> list:
    if not isinstance(items, list):
        raise TypeError("Girdi bir liste olmalıdır.")

    result = []

    for item in items:
        if item not in result:
            result.append(item)

    return result