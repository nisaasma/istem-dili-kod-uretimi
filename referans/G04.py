def remove_duplicates(items: list) -> list:
    if not isinstance(items, list):
        raise TypeError("items bir liste olmalı")
    sonuc = []
    for eleman in items:
        if eleman not in sonuc:
            sonuc.append(eleman)
    return sonuc
