def remove_duplicates(items: list) -> list:
    """Elemanların ilk görülme sırasını koruyarak tekrarları kaldırır.

    Orijinal listeyi değiştirmez, yeni bir liste döndürür.
    Hash'lenemeyen elemanları (ör. list, dict) da destekler.

    Raises:
        TypeError: items bir liste değilse.
    """
    if not isinstance(items, list):
        raise TypeError(
            f"items bir liste olmalıdır, {type(items).__name__} verildi"
        )

    result = []
    seen = set()          # hash'lenebilir elemanlar için hızlı kontrol
    unhashable_seen = []  # hash'lenemeyen elemanlar için yedek kontrol

    for item in items:
        try:
            if item in seen:
                continue
            seen.add(item)
        except TypeError:
            # list, dict, set gibi hash'lenemeyen elemanlar
            if item in unhashable_seen:
                continue
            unhashable_seen.append(item)
        result.append(item)

    return result