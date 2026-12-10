def merge_sorted_lists(list1: list[int], list2: list[int]) -> list[int]:
    """Merge two ascending-sorted integer lists into one ascending-sorted list.

    Raises:
        TypeError: If either argument is not a list.
    """
    if not isinstance(list1, list) or not isinstance(list2, list):
        raise TypeError("Both inputs must be lists.")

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

    # Add whatever is left in either list
    merged.extend(list1[i:])
    merged.extend(list2[j:])

    return merged