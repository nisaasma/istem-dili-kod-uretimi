from collections import Counter


def most_frequent_word(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("Expected a string for 'text'.")

    words = text.lower().split()
    if not words:
        raise ValueError("Input text must contain at least one non-whitespace word.")

    counts = Counter(words)
    best_word, _ = min(counts.items(), key=lambda item: (-item[1], item[0]))
    return best_word
