def merge_sorted_lists(list1: list[int], list2: list[int]) -> list[int]:
    if not isinstance(list1, list) or not isinstance(list2, list):
        raise TypeError("Both list1 and list2 must be lists.")

    merged: list[int] = []
    i = 0
    j = 0

    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            merged.append(list1[i])
            i += 1
        else:
            merged.append(list2[j])
            j += 1

    merged.extend(list1[i:])
    merged.extend(list2[j:])

    return merged
