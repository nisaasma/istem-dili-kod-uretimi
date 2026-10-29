"""G05 - second_largest testleri."""
from yardimci import aday_modulu, hata_bekle

second_largest = aday_modulu().second_largest


def test_basit_liste():
    assert second_largest([4, 9, 2, 7]) == 7


def test_tekrar_eden_en_buyuk():
    assert second_largest([5, 5, 3]) == 3


def test_negatif_sayilar():
    assert second_largest([-10, -3, -7]) == -7


def test_iki_eleman():
    assert second_largest([1, 2]) == 1


def test_hepsi_ayni():
    hata_bekle(ValueError, second_largest, [4, 4, 4])


def test_tek_eleman():
    hata_bekle(ValueError, second_largest, [8])


def test_bos_liste():
    hata_bekle(ValueError, second_largest, [])


def test_liste_olmayan_girdi():
    hata_bekle(TypeError, second_largest, 42)
