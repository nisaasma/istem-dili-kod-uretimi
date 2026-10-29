"""G07 - is_anagram testleri."""
from yardimci import aday_modulu, hata_bekle

is_anagram = aday_modulu().is_anagram


def test_anagram():
    assert is_anagram("listen", "silent") is True


def test_anagram_degil():
    assert is_anagram("hello", "world") is False


def test_buyuk_kucuk_harf_ve_bosluk():
    assert is_anagram("Dormitory", "dirty room") is True


def test_harf_sayisi_farkli():
    assert is_anagram("aab", "abb") is False


def test_iki_bos_metin():
    assert is_anagram("", "") is True


def test_ayni_kelime():
    assert is_anagram("kitap", "kitap") is True


def test_ilk_girdi_string_degil():
    hata_bekle(TypeError, is_anagram, 123, "321")


def test_ikinci_girdi_string_degil():
    hata_bekle(TypeError, is_anagram, "abc", ["a", "b", "c"])
