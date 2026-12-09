def merge_sorted_lists(list1: list[int], list2: list[int]) -> list[int]:
    if not isinstance(list1, list) or not isinstance(list2, list):
        raise TypeError("Her iki girdi de liste (list) olmalıdır.")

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

    if i < len1:
        merged.extend(list1[i:])
    if j < len2:
        merged.extend(list2[j:])

    return merged
