def reverse_words(sentence: str) -> str:
    """
    Cümledeki kelimeleri ters sırada döndürür.

    - Kelimeler bir veya daha fazla boşluk karakteriyle ayrılır.
    - Sonuçta kelimeler tek bir boşlukla ayrılır; başta ve sonda boşluk olmaz.
    - Kelimelerin içindeki harflerin sırası korunur.
    - Boş ya da yalnızca boşluklardan oluşan girdi için "" döner.

    Raises:
        TypeError: Girdi bir string değilse.
    """
    if not isinstance(sentence, str):
        raise TypeError(
            f"sentence bir str olmalı, {type(sentence).__name__} verildi"
        )

    # Argümansız split(), ardışık boşlukları tek ayraç sayar
    # ve baştaki/sondaki boşlukları atar.
    words = sentence.split()
    return " ".join(reversed(words))