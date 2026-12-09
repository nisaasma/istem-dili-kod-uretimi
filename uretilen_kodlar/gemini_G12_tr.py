def longest_common_prefix(words: list) -> str:
  if not isinstance(words, list):
    raise TypeError("words must be a list of strings.")

  for word in words:
    if not isinstance(word, str):
      raise TypeError("All elements in words must be strings.")

  if not words:
    return ""

  prefix = words[0]

  for word in words[1:]:
    while not word.startswith(prefix):
      prefix = prefix[:-1]
      if not prefix:
        return ""

  return prefix
