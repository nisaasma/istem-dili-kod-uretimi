"""G23 - merge_sorted_lists testleri."""
from yardimci import aday_modulu, hata_bekle

merge_sorted_lists = aday_modulu().merge_sorted_lists


def test_merge_sorted_lists_esit_uzunluk():
    assert merge_sorted_lists([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]


def test_merge_sorted_lists_farkli_uzunluk():
    assert merge_sorted_lists([1], [2, 3, 4]) == [1, 2, 3, 4]


def test_merge_sorted_lists_biri_bos():
    assert merge_sorted_lists([], [1, 2, 3]) == [1, 2, 3]


def test_merge_sorted_lists_digeri_bos():
    assert merge_sorted_lists([4, 5], []) == [4, 5]


def test_merge_sorted_lists_ikisi_de_bos():
    assert merge_sorted_lists([], []) == []


def test_merge_sorted_lists_tekrar_eden_elemanlar():
    assert merge_sorted_lists([1, 2, 2], [2, 3]) == [1, 2, 2, 2, 3]


def test_merge_sorted_lists_negatif_elemanlar():
    assert merge_sorted_lists([-5, -1], [-3, 0]) == [-5, -3, -1, 0]


def test_merge_sorted_lists_tamamen_ayrik_araliklar():
    assert merge_sorted_lists([1, 2], [3, 4]) == [1, 2, 3, 4]


def test_merge_sorted_lists_gecersiz_tip_birinci():
    hata_bekle(TypeError, merge_sorted_lists, "1,2", [3, 4])


def test_merge_sorted_lists_gecersiz_tip_ikinci():
    hata_bekle(TypeError, merge_sorted_lists, [1, 2], 123)