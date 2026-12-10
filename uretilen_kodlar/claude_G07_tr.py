from collections import Counter


def is_anagram(first: str, second: str) -> bool:
    """İki metin birbirinin anagramıysa True, değilse False döndürür.

    Boşluk karakterleri yok sayılır, büyük/küçük harf farkı gözetilmez.
    Girdilerden biri str değilse TypeError fırlatılır.
    """
    if not isinstance(first, str) or not isinstance(second, str):
        raise TypeError(
            f"Her iki argüman da str olmalı; "
            f"{type(first).__name__} ve {type(second).__name__} verildi."
        )

    def harf_sayilari(text: str) -> Counter:
        return Counter(ch for ch in text.casefold() if not ch.isspace())

    return harf_sayilari(first) == harf_sayilari(second)