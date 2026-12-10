def longest_common_prefix(words: list) -> str:
    """
    Verilen listedeki tüm stringlerin en uzun ortak önekini döndürür.

    - Liste boşsa veya ortak önek yoksa "" döndürür.
    - Büyük/küçük harf duyarlıdır ("A" ile "a" farklı kabul edilir).
    - Girdi liste değilse veya elemanlardan biri string değilse TypeError fırlatır.
    """
    if not isinstance(words, list):
        raise TypeError(
            f"words bir liste olmalı, {type(words).__name__} verildi"
        )

    for i, w in enumerate(words):
        if not isinstance(w, str):
            raise TypeError(
                f"words[{i}] bir string olmalı, {type(w).__name__} verildi"
            )

    if not words:
        return ""

    # Sözlük sırasına göre en küçük ve en büyük string'in ortak öneki,
    # listedeki tüm string'lerin ortak önekine eşittir.
    first, last = min(words), max(words)
    i = 0
    while i < len(first) and first[i] == last[i]:
        i += 1
    return first[:i]