def rotate_right(items: list, k: int) -> list:
    """
    Verilen listeyi k adım sağa döndürerek yeni bir liste döndürür.

    Her adımda son eleman listenin başına geçer.
    Orijinal liste değiştirilmez.

    Args:
        items: Döndürülecek liste.
        k: Sağa döndürme adım sayısı (negatif olmayan tam sayı).

    Returns:
        Döndürülmüş yeni liste.

    Raises:
        TypeError: items bir liste değilse veya k bir tam sayı değilse.
        ValueError: k negatifse.
    """
    if not isinstance(items, list):
        raise TypeError("items bir liste olmalıdır.")
    # bool, int'in alt sınıfı olduğu için ayrıca reddediliyor
    if not isinstance(k, int) or isinstance(k, bool):
        raise TypeError("k bir tam sayı olmalıdır.")
    if k < 0:
        raise ValueError("k negatif olamaz.")

    n = len(items)
    if n == 0:
        return []

    k %= n
    if k == 0:
        return items[:]  # orijinalin kopyası
    return items[-k:] + items[:-k]