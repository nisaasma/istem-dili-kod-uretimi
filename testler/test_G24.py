"""G24 - flatten_list testleri."""
from yardimci import aday_modulu, hata_bekle

flatten_list = aday_modulu().flatten_list


def test_flatten_list_tek_seviye_ic_ice():
    assert flatten_list([1, [2, 3], 4]) == [1, 2, 3, 4]


def test_flatten_list_cok_seviyeli_derin():
    assert flatten_list([[1, 2], [3, [4, 5]]]) == [1, 2, 3, 4, 5]


def test_flatten_list_zaten_duz():
    assert flatten_list([1, 2, 3]) == [1, 2, 3]


def test_flatten_list_bos_liste():
    assert flatten_list([]) == []


def test_flatten_list_bos_ic_listeler():
    assert flatten_list([[], [[]]]) == []


def test_flatten_list_bos_ve_dolu_karisik():
    assert flatten_list([1, [], [2, []], 3]) == [1, 2, 3]


def test_flatten_list_tek_elemanli_listeler():
    assert flatten_list([[[1]], [[2]]]) == [1, 2]


def test_flatten_list_farkli_veri_tipleri():
    assert flatten_list(["a", ["b", ["c"]]]) == ["a", "b", "c"]


def test_flatten_list_gecersiz_string_girdisi():
    hata_bekle(TypeError, flatten_list, "liste")


def test_flatten_list_gecersiz_int_girdisi():
    hata_bekle(TypeError, flatten_list, 123)