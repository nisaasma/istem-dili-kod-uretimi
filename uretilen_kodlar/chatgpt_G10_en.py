def most_frequent_word(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("Input must be a string")

    words = text.lower().split()

    if not words:
        raise ValueError("Text must not be empty or contain only whitespace")

    counts = {}

    for word in words:
        counts[word] = counts.get(word, 0) + 1

    return min(counts, key=lambda word: (-counts[word], word))