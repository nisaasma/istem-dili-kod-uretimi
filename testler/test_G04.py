"""G04 - remove_duplicates testleri."""
from yardimci import aday_modulu, hata_bekle

remove_duplicates = aday_modulu().remove_duplicates


def test_sayilar():
    assert remove_duplicates([3, 1, 3, 2, 1]) == [3, 1, 2]


def test_metinler():
    assert remove_duplicates(["elma", "armut", "elma"]) == ["elma", "armut"]


def test_tekrar_yok():
    assert remove_duplicates([1, 2, 3]) == [1, 2, 3]


def test_hepsi_ayni():
    assert remove_duplicates([7, 7, 7, 7]) == [7]


def test_bos_liste():
    assert remove_duplicates([]) == []


def test_orijinal_liste_degismez():
    liste = [1, 1, 2]
    remove_duplicates(liste)
    assert liste == [1, 1, 2]


def test_liste_olmayan_girdi():
    hata_bekle(TypeError, remove_duplicates, "aabb")
