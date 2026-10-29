"""G03 - count_vowels testleri."""
from yardimci import aday_modulu, hata_bekle

count_vowels = aday_modulu().count_vowels


def test_basit_kelime():
    assert count_vowels("programming") == 3


def test_buyuk_harfler():
    assert count_vowels("HELLO World") == 3


def test_sesli_harf_yok():
    assert count_vowels("rhythm 123!") == 0


def test_hepsi_sesli():
    assert count_vowels("aeiouAEIOU") == 10


def test_bos_metin():
    assert count_vowels("") == 0


def test_listede_olmayan_harfler_sayilmaz():
    assert count_vowels("öüy") == 0


def test_string_olmayan_girdi():
    hata_bekle(TypeError, count_vowels, ["a", "e"])
