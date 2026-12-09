BACK_VOWELS = frozenset({"a", "ı", "o", "u"})
FRONT_VOWELS = frozenset({"e", "i", "ö", "ü"})
ALL_VOWELS = BACK_VOWELS | FRONT_VOWELS


def cogul_yap(kelime: str) -> str:
    """Return the plural form of a lowercase Turkish noun using 2-way vowel harmony."""
    for char in reversed(kelime):
        if char in ALL_VOWELS:
            suffix = "lar" if char in BACK_VOWELS else "ler"
            return f"{kelime}{suffix}"
    raise ValueError("Input must contain at least one Turkish vowel.")
