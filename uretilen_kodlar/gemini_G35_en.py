VOWELS = set("aeıioöuü")


def hecele(kelime: str) -> list[str]:
    """Split a lowercase Turkish word into syllables."""
    if not kelime:
        return []

    # Locate the index of each vowel in the word.
    vowel_indices = [i for i, ch in enumerate(kelime) if ch in VOWELS]
    if not vowel_indices:
        return [kelime]

    syllables: list[str] = []
    start = 0

    for idx_pos in range(len(vowel_indices) - 1):
        curr_v = vowel_indices[idx_pos]
        next_v = vowel_indices[idx_pos + 1]
        consonants_between = next_v - curr_v - 1

        if consonants_between == 0:
            # Adjacent vowels (e.g., loanwords): split right after the current vowel.
            split_at = curr_v + 1
        elif consonants_between == 1:
            # V-C-V -> V | C-V (single consonant attaches to the next syllable).
            split_at = curr_v + 1
        else:
            # V-C1-C2... -> V-C1 | C2... (first consonant closes the current syllable).
            split_at = curr_v + 2

        syllables.append(kelime[start:split_at])
        start = split_at

    # Append the final syllable through the end of the word.
    syllables.append(kelime[start:])
    return syllables
