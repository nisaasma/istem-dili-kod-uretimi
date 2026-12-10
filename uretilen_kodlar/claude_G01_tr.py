def count_words(text: str) -> int:
    """
    Verilen metindeki kelime sayısını döndürür.

    Kelimeler bir veya daha fazla boşluk karakteriyle (boşluk, sekme,
    yeni satır vb.) ayrılır. Baştaki ve sondaki boşluklar yok sayılır.
    Metin boşsa veya yalnızca boşluklardan oluşuyorsa 0 döner.

    Raises:
        TypeError: Girdi bir string değilse.
    """
    if not isinstance(text, str):
        raise TypeError(
            f"text bir str olmalı, {type(text).__name__} verildi"
        )
    return len(text.split())