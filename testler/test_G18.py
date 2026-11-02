"""G18 - find_median testleri."""
from yardimci import aday_modulu, hata_bekle

find_median = aday_modulu().find_median


def test_find_median_tek_sayida_eleman():
    assert find_median([3, 1, 2]) == 2.0


def test_find_median_sirali_olmayan_tek():
    assert find_median([7, 1, 3, 4, 9]) == 4.0


def test_find_median_cift_sayida_eleman():
    assert find_median([1, 2, 3, 4]) == 2.5


def test_find_median_sirali_olmayan_cift():
    assert find_median([10, 2, 8, 4]) == 6.0


def test_find_median_tek_eleman():
    assert find_median([42]) == 42.0


def test_find_median_negatif_sayilar():
    assert find_median([-5, -1, -3]) == -3.0


def test_find_median_ayni_elemanlar():
    assert find_median([5, 5, 5, 5]) == 5.0


def test_find_median_ondalikli_sayilar():
    assert find_median([1.5, 3.5, 2.5]) == 2.5


def test_find_median_bos_liste():
    hata_bekle(ValueError, find_median, [])


def test_find_median_gecersiz_tip():
    hata_bekle(TypeError, find_median, "1,2,3")