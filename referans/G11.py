def flatten(items: list) -> list:
    if not isinstance(items, list):
        raise TypeError("items bir liste olmalı")
    sonuc = []
    for eleman in items:
        if isinstance(eleman, list):
            sonuc.extend(flatten(eleman))
        else:
            sonuc.append(eleman)
    return sonuc
