"""G22 - reverse_words testleri."""
from yardimci import aday_modulu, hata_bekle

reverse_words = aday_modulu().reverse_words


def test_reverse_words_temel():
    assert reverse_words("the sky is blue") == "blue is sky the"


def test_reverse_words_turkce_cumle():
    assert reverse_words("merhaba dunya kodlama") == "kodlama dunya merhaba"


def test_reverse_words_basta_sonda_bosluklar():
    assert reverse_words("  hello world  ") == "world hello"


def test_reverse_words_arada_coklu_bosluklar():
    assert reverse_words("a good   example") == "example good a"


def test_reverse_words_tek_kelime():
    assert reverse_words("Python") == "Python"


def test_reverse_words_bos_string():
    assert reverse_words("") == ""


def test_reverse_words_sadece_bosluklar():
    assert reverse_words("    ") == ""


def test_reverse_words_iki_kelime():
    assert reverse_words("sol sag") == "sag sol"


def test_reverse_words_gecersiz_sayi_tipi():
    hata_bekle(TypeError, reverse_words, 12345)


def test_reverse_words_gecersiz_liste_tipi():
    hata_bekle(TypeError, reverse_words, ["kelime"])