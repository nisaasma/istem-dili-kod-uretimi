def flatten(items: list) -> list:
    """İç içe listeleri, elemanların orijinal sırasını koruyarak düzleştirir.

    Yalnızca list tipindeki elemanlar açılır. Tuple, dict, str gibi diğer
    tüm değerler olduğu gibi tek eleman olarak eklenir.

    Raises:
        TypeError: items bir liste değilse.
    """
    if not isinstance(items, list):
        raise TypeError(
            f"items bir liste olmalı, {type(items).__name__} verildi"
        )

    result = []
    stack = [iter(items)]  # Her seviye için bir iterator tutulur

    while stack:
        for element in stack[-1]:
            if isinstance(element, list):
                stack.append(iter(element))  # Alt listeye in
                break
            result.append(element)
        else:
            stack.pop()  # Bu seviyedeki elemanlar bitti, üst seviyeye dön

    return result