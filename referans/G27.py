def vkn_gecerli_mi(vkn: str) -> bool:
    # 1) 10 haneli olmalı ve yalnızca rakam içermeli
    if not isinstance(vkn, str) or len(vkn) != 10 or not vkn.isascii() or not vkn.isdigit():
        return False
    toplam = 0
    # 2) İlk 9 hanenin her biri için:
    for i in range(9):
        ara = (int(vkn[i]) + 9 - i) % 10       # haneye (9 - sıra) ekle, mod 10
        if ara != 0:
            # 2'nin (9 - sıra). kuvvetiyle çarp, mod 9; sonuç 0 çıkarsa 9 say
            toplam += (ara * 2 ** (9 - i)) % 9 or 9
    # 3) Kontrol hanesi = (10 - toplam mod 10) mod 10
    return (10 - toplam % 10) % 10 == int(vkn[9])
