def remove_duplicates(items: list) -> list:
  if not isinstance(items, list):
    raise TypeError("Expected a list for 'items'.")

  seen = set()
  result = []

  for item in items:
    if item not in seen:
      seen.add(item)
      result.append(item)

  return result
