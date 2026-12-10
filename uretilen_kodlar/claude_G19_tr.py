def is_valid_parentheses(s: str) -> bool:
    """
    s içindeki parantezlerin dengeli ve doğru sırada kapatılıp
    kapatılmadığını kontrol eder. (), [] ve {} türlerini destekler.

    Raises:
        TypeError: s bir string değilse.
    """
    if not isinstance(s, str):
        raise TypeError(f"s bir str olmalı, {type(s).__name__} verildi")

    eslesme = {')': '(', ']': '[', '}': '{'}
    acilanlar = set(eslesme.values())
    yigin = []

    for ch in s:
        if ch in acilanlar:
            yigin.append(ch)
        elif ch in eslesme:
            if not yigin or yigin.pop() != eslesme[ch]:
                return False
        # Parantez olmayan karakterler yok sayılır.

    return not yigin