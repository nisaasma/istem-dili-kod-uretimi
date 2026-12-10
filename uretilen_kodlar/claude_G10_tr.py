from collections import Counter


def most_frequent_word(text: str) -> str:
    """Metinde en sık geçen kelimeyi küçük harfle döndürür.

    Kelimeler bir veya daha fazla boşluk karakteriyle ayrılır.
    Büyük/küçük harf ayrımı yapılmaz. Eşitlik durumunda alfabetik
    sırada ilk gelen kelime döndürülür.

    Raises:
        TypeError: Girdi bir string değilse.
        ValueError: Metin boşsa veya yalnızca boşluk karakterlerinden oluşuyorsa.
    """
    if not isinstance(text, str):
        raise TypeError(f"text bir str olmalı, {type(text).__name__} verildi")

    words = text.lower().split()  # split() tüm boşluk türlerini ve ardışık boşlukları işler
    if not words:
        raise ValueError("Metin boş veya yalnızca boşluk karakterlerinden oluşuyor")

    counts = Counter(words)
    max_count = max(counts.values())
    return min(word for word, count in counts.items() if count == max_count)