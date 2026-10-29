"""G09 - rotate_right testleri."""
from yardimci import aday_modulu, hata_bekle

rotate_right = aday_modulu().rotate_right


def test_ornek():
    assert rotate_right([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]


def test_sifir_adim():
    assert rotate_right([1, 2, 3], 0) == [1, 2, 3]


def test_uzunluktan_buyuk_k():
    assert rotate_right([1, 2, 3], 7) == [3, 1, 2]


def test_uzunluk_kadar_k():
    assert rotate_right(["a", "b", "c"], 3) == ["a", "b", "c"]


def test_bos_liste():
    assert rotate_right([], 4) == []


def test_orijinal_liste_degismez():
    liste = [1, 2, 3]
    rotate_right(liste, 1)
    assert liste == [1, 2, 3]


def test_negatif_k():
    hata_bekle(ValueError, rotate_right, [1, 2, 3], -1)


def test_liste_olmayan_girdi():
    hata_bekle(TypeError, rotate_right, "abc", 1)


def test_k_tam_sayi_degil():
    hata_bekle(TypeError, rotate_right, [1, 2, 3], "2")
