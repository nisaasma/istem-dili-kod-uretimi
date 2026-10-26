# Türk alfabesine özgü 12 harf (6 küçük + 6 büyük) ve karşılıkları
DONUSUM = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")


def ascii_yap(metin: str) -> str:
    # Not: unicodedata ile aksan silme yöntemi "ı" harfinde işe yaramaz,
    # çünkü "ı" aksanlı bir "i" değil, ayrı bir harftir.
    return metin.translate(DONUSUM)
