def merge_sorted_lists(list1: list[int], list2: list[int]) -> list[int]:
    """
    Artan sırada sıralı iki tam sayı listesini tek bir sıralı listede birleştirir.

    Args:
        list1: Artan sırada sıralı tam sayı listesi.
        list2: Artan sırada sıralı tam sayı listesi.

    Returns:
        İki listenin tüm elemanlarını artan sırada içeren yeni bir liste.

    Raises:
        TypeError: Girdilerden herhangi biri liste değilse.
    """
    if not isinstance(list1, list):
        raise TypeError(f"list1 bir liste olmalı, {type(list1).__name__} verildi")
    if not isinstance(list2, list):
        raise TypeError(f"list2 bir liste olmalı, {type(list2).__name__} verildi")

    merged: list[int] = []
    i, j = 0, 0
    len1, len2 = len(list1), len(list2)

    while i < len1 and j < len2:
        if list1[i] <= list2[j]:
            merged.append(list1[i])
            i += 1
        else:
            merged.append(list2[j])
            j += 1

    # Kalan elemanları ekle (en fazla biri boş değildir)
    merged.extend(list1[i:])
    merged.extend(list2[j:])

    return merged