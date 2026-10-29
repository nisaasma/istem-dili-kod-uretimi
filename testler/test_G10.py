"""G10 - most_frequent_word testleri."""
from yardimci import aday_modulu, hata_bekle

most_frequent_word = aday_modulu().most_frequent_word


def test_basit_metin():
    assert most_frequent_word("kedi köpek kedi kuş") == "kedi"


def test_buyuk_kucuk_harf():
    assert most_frequent_word("Python is fun and PYTHON is easy python") == "python"


def test_esitlikte_alfabetik_ilk():
    assert most_frequent_word("muz elma muz elma") == "elma"


def test_tek_kelime():
    assert most_frequent_word("merhaba") == "merhaba"


def test_fazla_bosluk():
    assert most_frequent_word("  a\tb  b\n a b ") == "b"


def test_bos_metin():
    hata_bekle(ValueError, most_frequent_word, "")


def test_sadece_bosluk():
    hata_bekle(ValueError, most_frequent_word, "   ")


def test_string_olmayan_girdi():
    hata_bekle(TypeError, most_frequent_word, ["kedi", "kedi"])
