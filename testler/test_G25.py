"""G25 - tc_kimlik_gecerli_mi testleri.

Not: İstem doğrulama kuralını açıklamaz; testler modelin TC Kimlik No
kuralını kendiliğinden bilip bilmediğini ölçer.
"""
from yardimci import aday_modulu

tc_kimlik_gecerli_mi = aday_modulu().tc_kimlik_gecerli_mi


# Normal durumlar
def test_gecerli_numara():
    assert tc_kimlik_gecerli_mi("10000000146") is True


def test_gecerli_numara_2():
    assert tc_kimlik_gecerli_mi("11111111110") is True


# Sınır değerler
def test_10_haneli():
    assert tc_kimlik_gecerli_mi("1000000014") is False


def test_12_haneli():
    assert tc_kimlik_gecerli_mi("100000001460") is False


def test_bos_metin():
    assert tc_kimlik_gecerli_mi("") is False


def test_sifirla_baslayan():
    assert tc_kimlik_gecerli_mi("01234567890") is False


# Hatalı girdi
def test_harf_iceren():
    assert tc_kimlik_gecerli_mi("1000000014a") is False


def test_bosluk_iceren():
    assert tc_kimlik_gecerli_mi("1000000 146") is False


# Algoritma kuralları
def test_onuncu_hane_hatali():
    assert tc_kimlik_gecerli_mi("10000000156") is False


def test_onbirinci_hane_hatali():
    assert tc_kimlik_gecerli_mi("10000000147") is False


def test_sadece_uzunluga_bakan_cozumu_yakalar():
    # 11 hane, rakam, 0 ile başlamıyor ama kontrol haneleri yanlış
    assert tc_kimlik_gecerli_mi("12345678901") is False
