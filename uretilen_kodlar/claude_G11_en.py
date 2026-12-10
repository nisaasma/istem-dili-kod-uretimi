def flatten(items: list) -> list:
    """Return a new flat list of all non-list elements in `items`, in order.

    Nested lists at any depth are expanded; empty nested lists contribute
    nothing. The input list is not modified.

    Raises:
        TypeError: if `items` is not a list.
    """
    if not isinstance(items, list):
        raise TypeError(f"flatten() expects a list, got {type(items).__name__}")

    result = []
    stack = [iter(items)]  # explicit stack avoids recursion-depth limits

    while stack:
        for element in stack[-1]:
            if isinstance(element, list):
                stack.append(iter(element))
                break  # descend into the nested list first
            result.append(element)
        else:
            stack.pop()  # current list exhausted; return to its parent

    return result