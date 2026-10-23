"""G01 - count_words testleri."""
from yardimci import aday_modulu, hata_bekle

count_words = aday_modulu().count_words


# Normal durumlar
def test_basit_cumle():
    assert count_words("merhaba dünya nasılsın") == 3


def test_tek_kelime():
    assert count_words("python") == 1


# Sınır değerler
def test_bos_metin():
    assert count_words("") == 0


def test_sadece_bosluk():
    assert count_words("   \t\n  ") == 0


def test_coklu_bosluk_ve_satir():
    assert count_words("  bir   iki\tüç\ndört  ") == 4


# Hatalı girdi
def test_string_olmayan_girdi():
    hata_bekle(TypeError, count_words, 123)


def test_none_girdi():
    hata_bekle(TypeError, count_words, None)
