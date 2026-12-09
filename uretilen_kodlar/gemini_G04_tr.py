def remove_duplicates(items: list) -> list:
    if not isinstance(items, list):
        raise TypeError("items parametresi bir liste (list) olmalıdır.")

    return list(dict.fromkeys(items))
