"""G31 - turkce_buyuk_harf testleri.

Not: Python'un str.upper() fonksiyonu "i" harfini "I" yapar. Türkçede
"i" -> "İ" ve "ı" -> "I" olmalıdır; testler modelin bunu bilip bilmediğini ölçer.
"""
from yardimci import aday_modulu

turkce_buyuk_harf = aday_modulu().turkce_buyuk_harf


# Normal durumlar
def test_noktali_i():
    assert turkce_buyuk_harf("istanbul") == "İSTANBUL"


def test_noktasiz_i():
    assert turkce_buyuk_harf("ılık") == "ILIK"


def test_tum_turkce_harfler():
    assert turkce_buyuk_harf("çiğdem şöyle güldü") == "ÇİĞDEM ŞÖYLE GÜLDÜ"


def test_i_ve_ı_bir_arada():
    assert turkce_buyuk_harf("ışık ve iğne") == "IŞIK VE İĞNE"


def test_karisik_harfler():
    assert turkce_buyuk_harf("Iğdır ile İzmir") == "IĞDIR İLE İZMİR"


# Sınır değerler
def test_bos_metin():
    assert turkce_buyuk_harf("") == ""


def test_zaten_buyuk():
    assert turkce_buyuk_harf("ANKARA") == "ANKARA"


# Harf olmayan karakterler
def test_rakam_ve_noktalama():
    assert turkce_buyuk_harf("bilgi-2026, iyi!") == "BİLGİ-2026, İYİ!"
