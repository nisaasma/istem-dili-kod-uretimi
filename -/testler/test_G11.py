"""G11 - flatten testleri."""
from yardimci import aday_modulu, hata_bekle

flatten = aday_modulu().flatten


def test_ornek():
    assert flatten([1, [2, [3, 4]], 5]) == [1, 2, 3, 4, 5]


def test_zaten_duz():
    assert flatten([1, 2, 3]) == [1, 2, 3]


def test_derin_ic_ice():
    assert flatten([[[["a"]]], "b"]) == ["a", "b"]


def test_bos_ic_listeler():
    assert flatten([[], [1, []], [[]], 2]) == [1, 2]


def test_bos_liste():
    assert flatten([]) == []


def test_metinler_bolunmez():
    assert flatten(["abc", ["de"]]) == ["abc", "de"]


def test_orijinal_liste_degismez():
    liste = [1, [2, 3]]
    flatten(liste)
    assert liste == [1, [2, 3]]


def test_liste_olmayan_girdi():
    hata_bekle(TypeError, flatten, (1, 2, 3))
