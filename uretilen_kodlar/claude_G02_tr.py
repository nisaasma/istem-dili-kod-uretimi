def is_palindrome(text: str) -> bool:
    """Metnin palindrom olup olmadığını döndürür.

    Yalnızca harfler ve rakamlar dikkate alınır; boşluklar ve noktalama
    işaretleri yok sayılır. Büyük/küçük harf farkı gözetilmez.
    Boş string (veya hiç harf/rakam içermeyen string) palindrom kabul edilir.

    Raises:
        TypeError: Girdi bir string değilse.
    """
    if not isinstance(text, str):
        raise TypeError(f"text bir str olmalı, {type(text).__name__} verildi")

    # Önce casefold, sonra filtre: "İ" gibi çok karakterli dönüşümlerde
    # oluşan birleştirici işaretler de bu sayede ayıklanır.
    cleaned = [ch for ch in text.casefold() if ch.isalnum()]

    left, right = 0, len(cleaned) - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True


if __name__ == "__main__":
    assert is_palindrome("") is True
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("Ey Edip Adana'da pide ye") is True
    assert is_palindrome("12321") is True
    assert is_palindrome("Merhaba") is False
    assert is_palindrome("!!! ...") is True
    try:
        is_palindrome(12321)
    except TypeError:
        pass
    else:
        raise AssertionError("TypeError bekleniyordu")
    print("Tüm testler geçti.")