from collections import Counter


def most_frequent_word(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    words = text.lower().split()
    if not words:
        raise ValueError("text must contain at least one word")

    counts = Counter(words)
    max_count = max(counts.values())

    return min(word for word, count in counts.items() if count == max_count)
