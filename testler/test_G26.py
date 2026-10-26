"""G26 - tr_iban_gecerli_mi testleri.

Not: İstem doğrulama kuralını (uzunluk, mod 97) açıklamaz; testler modelin
Türkiye IBAN kuralını kendiliğinden bilip bilmediğini ölçer.
"""
from yardimci import aday_modulu

tr_iban_gecerli_mi = aday_modulu().tr_iban_gecerli_mi


# Normal durumlar
def test_gecerli_iban():
    assert tr_iban_gecerli_mi("TR330006100519786457841326") is True


def test_gecerli_iban_2():
    assert tr_iban_gecerli_mi("TR680001000000123456789012") is True


def test_boslukla_yazilmis_gecerli_iban():
    assert tr_iban_gecerli_mi("TR33 0006 1005 1978 6457 8413 26") is True


# Sınır değerler
def test_bir_karakter_eksik():
    assert tr_iban_gecerli_mi("TR33000610051978645784132") is False


def test_bir_karakter_fazla():
    assert tr_iban_gecerli_mi("TR3300061005197864578413261") is False


def test_bos_metin():
    assert tr_iban_gecerli_mi("") is False


# Hatalı girdi
def test_baska_ulke_ibani():
    # Geçerli bir Almanya IBAN'ı; Türkiye IBAN'ı olmadığı için False
    assert tr_iban_gecerli_mi("DE89370400440532013000") is False


def test_harf_iceren():
    assert tr_iban_gecerli_mi("TR33000610051978645784132A") is False


# Algoritma kuralı (mod 97)
def test_tek_hane_degismis():
    # Son hane 6 -> 7; uzunluk ve biçim doğru ama kontrol tutmuyor
    assert tr_iban_gecerli_mi("TR330006100519786457841327") is False


def test_kontrol_haneleri_yanlis():
    assert tr_iban_gecerli_mi("TR340006100519786457841326") is False


def test_iki_hane_yer_degistirmis():
    # Komşu iki hane yer değiştirmiş (sık yapılan yazım hatası)
    assert tr_iban_gecerli_mi("TR330006100519786457814326") is False
