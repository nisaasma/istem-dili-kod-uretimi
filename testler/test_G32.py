"""G32 - turkce_sirala testleri.

Not: Python'un sorted() fonksiyonu Unicode sırasına göre sıralar ve
Türkçe harfleri (ç, ğ, ı, ö, ş, ü) yanlış yere koyar. Türk alfabesi sırası:
a b c ç d e f g ğ h ı i j k l m n o ö p r s ş t u ü v y z
"""
from yardimci import aday_modulu

turkce_sirala = aday_modulu().turkce_sirala


# Her Türkçe harfin yerini ayrı ayrı test eder
def test_c_ve_ç():
    assert turkce_sirala(["dal", "çay", "cam"]) == ["cam", "çay", "dal"]


def test_ı_i_den_once_gelir():
    assert turkce_sirala(["inek", "ırmak", "ılık"]) == ["ılık", "ırmak", "inek"]


def test_ğ_kelime_ortasinda():
    # Unicode sırasında ğ, l'den sonra gelir; Türk alfabesinde önce
    assert turkce_sirala(["dalga", "dağlar"]) == ["dağlar", "dalga"]


def test_o_ve_ö():
    assert turkce_sirala(["pazar", "öğle", "oda"]) == ["oda", "öğle", "pazar"]


def test_s_ve_ş():
    assert turkce_sirala(["tuz", "şeker", "sabun"]) == ["sabun", "şeker", "tuz"]


def test_u_ve_ü():
    assert turkce_sirala(["vazo", "üzüm", "uçak"]) == ["uçak", "üzüm", "vazo"]


# Ön ek ve karışık durumlar
def test_on_ek():
    assert turkce_sirala(["ağır", "ağaç", "ağ"]) == ["ağ", "ağaç", "ağır"]


def test_zaten_sirali():
    assert turkce_sirala(["araba", "bebek", "ceviz"]) == ["araba", "bebek", "ceviz"]


# Sınır değerler
def test_bos_liste():
    assert turkce_sirala([]) == []


def test_tek_kelime():
    assert turkce_sirala(["şehir"]) == ["şehir"]
