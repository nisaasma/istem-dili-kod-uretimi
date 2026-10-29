"""G08 - compress testleri."""
from yardimci import aday_modulu, hata_bekle

compress = aday_modulu().compress


def test_ornek():
    assert compress("aaabcc") == "a3b1c2"


def test_tekrar_yok():
    assert compress("abc") == "a1b1c1"


def test_ayni_harf_ayri_gruplar():
    assert compress("aabaa") == "a2b1a2"


def test_buyuk_kucuk_harf_farkli():
    assert compress("aAA") == "a1A2"


def test_uzun_tekrar():
    assert compress("z" * 12) == "z12"


def test_bos_metin():
    assert compress("") == ""


def test_tek_karakter():
    assert compress("x") == "x1"


def test_string_olmayan_girdi():
    hata_bekle(TypeError, compress, 111)
