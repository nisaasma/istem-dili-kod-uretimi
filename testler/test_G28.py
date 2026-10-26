"""G28 - cep_telefonu_normalize testleri.

Not: İstem kabul edilen yazım biçimlerini (kapsamı) belirtir, ancak Türkiye
cep telefonu numarasının kuralını (ülke kodu 90, 5 ile başlayan 10 hane)
açıklamaz.
"""
from yardimci import aday_modulu

cep_telefonu_normalize = aday_modulu().cep_telefonu_normalize

HEDEF = "+905321234567"


# Normal durumlar: farklı yazım biçimleri
def test_sifirla_baslayan():
    assert cep_telefonu_normalize("05321234567") == HEDEF


def test_sifirsiz():
    assert cep_telefonu_normalize("5321234567") == HEDEF


def test_ulke_kodlu_bosluklu():
    assert cep_telefonu_normalize("+90 532 123 45 67") == HEDEF


def test_parantez_ve_tire():
    assert cep_telefonu_normalize("0 (532) 123-45-67") == HEDEF


def test_artisiz_ulke_kodu():
    assert cep_telefonu_normalize("905321234567") == HEDEF


def test_zaten_standart_bicim():
    assert cep_telefonu_normalize(HEDEF) == HEDEF


# Sınır değerler: hane sayısı
def test_bir_hane_eksik():
    assert cep_telefonu_normalize("0532123456") is None


def test_bir_hane_fazla():
    assert cep_telefonu_normalize("053212345678") is None


def test_bos_metin():
    assert cep_telefonu_normalize("") is None


# Türkiye'ye özgü kural
def test_sabit_hat():
    # İstanbul Avrupa yakası sabit hattı; cep telefonu değil
    assert cep_telefonu_normalize("0212 123 45 67") is None


def test_baska_ulke():
    assert cep_telefonu_normalize("+44 7911 123456") is None


# Hatalı girdi
def test_harf_iceren():
    assert cep_telefonu_normalize("0532123456a") is None
