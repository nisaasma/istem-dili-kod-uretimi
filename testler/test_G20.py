"""G20 - binary_search testleri."""
from yardimci import aday_modulu, hata_bekle

binary_search = aday_modulu().binary_search


def test_binary_search_ortada_bulunan():
    assert binary_search([1, 3, 5, 7, 9], 5) == 2


def test_binary_search_basta_bulunan():
    assert binary_search([1, 3, 5, 7, 9], 1) == 0


def test_binary_search_sonda_bulunan():
    assert binary_search([1, 3, 5, 7, 9], 9) == 4


def test_binary_search_cift_sayida_eleman():
    assert binary_search([2, 4, 6, 8], 6) == 2


def test_binary_search_tek_elemanli_bulunan():
    assert binary_search([5], 5) == 0


def test_binary_search_tek_elemanli_bulunamayan():
    assert binary_search([5], 3) == -1


def test_binary_search_aralik_disi_kucuk():
    assert binary_search([10, 20, 30], 5) == -1


def test_binary_search_aralik_disi_buyuk():
    assert binary_search([10, 20, 30], 40) == -1


def test_binary_search_bos_liste():
    assert binary_search([], 1) == -1


def test_binary_search_gecersiz_tipler():
    hata_bekle(TypeError, binary_search, "123", 2)
    hata_bekle(TypeError, binary_search, [1, 2, 3], "2")