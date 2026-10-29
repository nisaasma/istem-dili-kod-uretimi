"""G12 - is_balanced testleri."""
from yardimci import aday_modulu, hata_bekle

is_balanced = aday_modulu().is_balanced


def test_dengeli():
    assert is_balanced("([]{})") is True


def test_yanlis_sira():
    assert is_balanced("([)]") is False


def test_kapanmayan():
    assert is_balanced("((") is False


def test_once_kapanan():
    assert is_balanced(")(") is False


def test_diger_karakterler():
    assert is_balanced("if (x[0] > 1) { y = (2 + 3); }") is True


def test_bos_metin():
    assert is_balanced("") is True


def test_parantez_yok():
    assert is_balanced("merhaba") is True


def test_string_olmayan_girdi():
    hata_bekle(TypeError, is_balanced, None)
