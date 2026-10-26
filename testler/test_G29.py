"""G29 - tl_bicimlendir testleri.

Not: İstem sembolün yerini ve ondalık basamak sayısını (kapsamı) belirtir,
ancak Türkiye'deki ayırıcıları (binlik: nokta, ondalık: virgül) açıklamaz.
"""
from yardimci import aday_modulu

tl_bicimlendir = aday_modulu().tl_bicimlendir


# Normal durumlar
def test_binlik_ve_ondalik():
    assert tl_bicimlendir(1234.5) == "1.234,50 ₺"


def test_milyonlar():
    assert tl_bicimlendir(1234567.89) == "1.234.567,89 ₺"


def test_binden_kucuk():
    assert tl_bicimlendir(12.3) == "12,30 ₺"


def test_tam_sayi_girdi():
    assert tl_bicimlendir(50) == "50,00 ₺"


# Sınır değerler
def test_sifir():
    assert tl_bicimlendir(0) == "0,00 ₺"


def test_tam_bin():
    assert tl_bicimlendir(1000) == "1.000,00 ₺"


def test_bin_altinda_en_buyuk():
    assert tl_bicimlendir(999.99) == "999,99 ₺"


def test_kuruslarin_yuvarlanmasi():
    assert tl_bicimlendir(1500.678) == "1.500,68 ₺"
