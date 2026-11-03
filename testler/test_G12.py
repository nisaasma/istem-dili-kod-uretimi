"""G12 - longest_common_prefix testleri."""
from yardimci import aday_modulu, hata_bekle

longest_common_prefix = aday_modulu().longest_common_prefix


def test_ortak_onek_var():
    assert longest_common_prefix(["flower", "flow", "flight"]) == "fl"


def test_uzun_ortak_onek():
    assert longest_common_prefix(["interview", "internet", "interval"]) == "inter"


def test_ortak_onek_yok():
    assert longest_common_prefix(["dog", "racecar", "car"]) == ""


def test_tek_eleman():
    assert longest_common_prefix(["kitap"]) == "kitap"


def test_ayni_kelimeler():
    assert longest_common_prefix(["abc", "abc", "abc"]) == "abc"


def test_bos_liste():
    assert longest_common_prefix([]) == ""


def test_listede_bos_string():
    assert longest_common_prefix(["", "abc"]) == ""


def test_buyuk_kucuk_harf_farkli():
    assert longest_common_prefix(["Apple", "apple"]) == ""


def test_liste_olmayan_girdi():
    hata_bekle(TypeError, longest_common_prefix, "flower")


def test_string_olmayan_eleman():
    hata_bekle(TypeError, longest_common_prefix, ["abc", 123])
