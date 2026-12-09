SESLILER = frozenset("aeıioöuü")

# Common onset consonant pairs kept together when preceded by another consonant
# (e.g., "ek-stra", "kon-tras-t", "pro-je")
ONSET_PAIRS = frozenset({
    "bl", "br", "dr", "fl", "fr", "gl", "gr",
    "kl", "kr", "pl", "pr", "sk", "sl", "sm",
    "sn", "sp", "st", "tr", "vr",
})


def hecele(kelime: str) -> list[str]:
    """Split a lowercase Turkish word into syllables."""
    if not kelime:
        return []

    n = len(kelime)
    # Mark indices where a new syllable begins
    starts = [False] * n
    starts[0] = True

    # Find all vowel positions
    vowel_indices = [i for i, ch in enumerate(kelime) if ch in SESLILER]

    # Each vowel after the first anchors a new syllable.
    # Determine how many preceding consonants attach to this syllable.
    for idx_pos in range(1, len(vowel_indices)):
        v_curr = vowel_indices[idx_pos]
        v_prev = vowel_indices[idx_pos - 1]

        # Consonants strictly between the previous vowel and current vowel
        cons_start = v_prev + 1
        cons_end = v_curr  # exclusive
        cons_count = cons_end - cons_start

        if cons_count == 0:
            # Adjacent vowels (e.g., "saat" -> "sa-at", "şiir" -> "şi-ir")
            starts[v_curr] = True
        elif cons_count == 1:
            # Single consonant between vowels goes to the following syllable (V-CV)
            starts[cons_start] = True
        else:
            # Two or more consonants between vowels:
            # Normally the last consonant attaches to the new syllable (VC-CV),
            # unless the last two form a recognized onset cluster preceded by a consonant.
            split_at = cons_end - 1
            if cons_count >= 3:
                pair = kelime[cons_end - 2 : cons_end]
                if pair in ONSET_PAIRS:
                    split_at = cons_end - 2
            starts[split_at] = True

    # Slice the word at each syllable start
    cut_positions = [i for i, is_start in enumerate(starts) if is_start] + [n]
    return [kelime[cut_positions[i] : cut_positions[i + 1]] for i in range(len(cut_positions) - 1)]
