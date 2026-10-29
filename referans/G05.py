def second_largest(numbers: list) -> int:
    if not isinstance(numbers, list):
        raise TypeError("numbers bir liste olmalı")
    farkli = sorted(set(numbers), reverse=True)
    if len(farkli) < 2:
        raise ValueError("en az iki farklı sayı gerekli")
    return farkli[1]
