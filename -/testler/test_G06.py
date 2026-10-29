"""G06 - reverse_words testleri."""
from yardimci import aday_modulu, hata_bekle

reverse_words = aday_modulu().reverse_words


def test_basit_cumle():
    assert reverse_words("bugün hava çok güzel") == "güzel çok hava bugün"


def test_tek_kelime():
    assert reverse_words("merhaba") == "merhaba"


def test_fazla_bosluklar():
    assert reverse_words("  bir   iki\tüç  ") == "üç iki bir"


def test_noktalama_kelimeyle_kalir():
    assert reverse_words("Hello, world!") == "world! Hello,"


def test_bos_metin():
    assert reverse_words("") == ""


def test_sadece_bosluk():
    assert reverse_words("   ") == ""


def test_string_olmayan_girdi():
    hata_bekle(TypeError, reverse_words, None)
