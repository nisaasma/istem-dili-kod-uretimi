"""G27 - vkn_gecerli_mi testleri.

Not: İstem algoritmayı açıklamaz. Test değerleri python-stdnum
kütüphanesindeki VKN doğrulamasıyla karşılaştırılarak seçilmiştir.
"""
from yardimci import aday_modulu

vkn_gecerli_mi = aday_modulu().vkn_gecerli_mi


# Normal durumlar
def test_gecerli_vkn():
    assert vkn_gecerli_mi("4540536920") is True


def test_gecerli_vkn_2():
    assert vkn_gecerli_mi("9791285124") is True


def test_gecerli_vkn_3():
    assert vkn_gecerli_mi("5931664235") is True


# Sınır değerler
def test_9_haneli():
    assert vkn_gecerli_mi("454053692") is False


def test_11_haneli():
    # TC Kimlik No uzunluğu; VKN değildir
    assert vkn_gecerli_mi("45405369201") is False


# Hatalı girdi
def test_harf_iceren():
    assert vkn_gecerli_mi("454053692A") is False


# Algoritma kuralı
def test_kontrol_hanesi_yanlis():
    assert vkn_gecerli_mi("4540536921") is False


def test_kontrol_hanesi_yanlis_2():
    assert vkn_gecerli_mi("9791285125") is False


# Algoritmanın ince noktası: ara değer 9'un katına denk geldiğinde
# sonuç 0 değil 9 sayılır. Bu kuralı atlayan çözümler aşağıdakilerde yanılır.
def test_ince_kural_gecerli():
    assert vkn_gecerli_mi("1648200381") is True


def test_ince_kural_gecerli_2():
    assert vkn_gecerli_mi("6423455429") is True


def test_ince_kural_gecersiz():
    assert vkn_gecerli_mi("1161042648") is False
