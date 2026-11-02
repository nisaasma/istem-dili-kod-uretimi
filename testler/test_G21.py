"""G21 - top_k_frequent testleri."""
from yardimci import aday_modulu, hata_bekle

top_k_frequent = aday_modulu().top_k_frequent


def test_top_k_frequent_temel():
    assert top_k_frequent([1, 1, 1, 2, 2, 3], 2) == [1, 2]


def test_top_k_frequent_k_bir():
    assert top_k_frequent([1, 1, 2, 2, 2, 3], 1) == [2]


def test_top_k_frequent_tek_eleman():
    assert top_k_frequent([5], 1) == [5]


def test_top_k_frequent_esit_frekans_siralama():
    assert top_k_frequent([4, 2], 2) == [2, 4]


def test_top_k_frequent_tum_elemanlar_ayni():
    assert top_k_frequent([3, 3, 3, 3], 1) == [3]


def test_top_k_frequent_k_eleman_sayisina_esit():
    assert top_k_frequent([3, 1, 2], 3) == [1, 2, 3]


def test_top_k_frequent_negatif_sayilar():
    assert top_k_frequent([-1, -1, -2, -2, -2], 1) == [-2]


def test_top_k_frequent_bos_liste():
    assert top_k_frequent([], 0) == []


def test_top_k_frequent_gecersiz_liste_tipi():
    hata_bekle(TypeError, top_k_frequent, "1122", 1)


def test_top_k_frequent_gecersiz_k_tipi():
    hata_bekle(TypeError, top_k_frequent, [1, 2], "1")