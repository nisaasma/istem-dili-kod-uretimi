"""G02 - is_palindrome testleri."""
from yardimci import aday_modulu, hata_bekle

is_palindrome = aday_modulu().is_palindrome


def test_basit_palindrom():
    assert is_palindrome("kayak") is True


def test_palindrom_degil():
    assert is_palindrome("python") is False


def test_bosluk_ve_buyuk_harf():
    assert is_palindrome("Ey Edip Adanada pide ye") is True


def test_noktalama():
    assert is_palindrome("A man, a plan, a canal: Panama!") is True


def test_rakamlar():
    assert is_palindrome("12321") is True
    assert is_palindrome("12345") is False


def test_bos_metin():
    assert is_palindrome("") is True


def test_tek_karakter():
    assert is_palindrome("a") is True


def test_string_olmayan_girdi():
    hata_bekle(TypeError, is_palindrome, 12321)
