"""G35 - hecele testleri.

Türkçe hece kuralı: Her hecede bir ünlü bulunur. İki ünlü arasındaki
ünsüzlerden yalnızca sonuncusu sonraki heceye geçer.
"""
from yardimci import aday_modulu

hecele = aday_modulu().hecele


# İki ünlü arasında tek ünsüz -> ünsüz sonraki heceye
def test_tek_unsuz():
    assert hecele("araba") == ["a", "ra", "ba"]


def test_ilk_hece_tek_unlu():
    assert hecele("okul") == ["o", "kul"]


# İki ünsüz -> ikiye bölünür
def test_iki_unsuz():
    assert hecele("elma") == ["el", "ma"]


def test_karisik():
    assert hecele("kitaplık") == ["ki", "tap", "lık"]


def test_uzun_kelime():
    assert hecele("bilgisayar") == ["bil", "gi", "sa", "yar"]


def test_istanbul():
    assert hecele("istanbul") == ["is", "tan", "bul"]


# Üç ünsüz -> ikisi önceki, biri sonraki heceye
def test_uc_unsuz():
    assert hecele("türkçe") == ["türk", "çe"]


def test_uc_unsuz_2():
    assert hecele("kontrol") == ["kont", "rol"]


# Yan yana iki ünlü -> ayrılır
def test_yan_yana_unlu():
    assert hecele("saat") == ["sa", "at"]


def test_yan_yana_unlu_2():
    assert hecele("şiir") == ["şi", "ir"]


# Kelime başındaki ünsüz kümesi bölünmez
def test_bas_unsuz_kumesi():
    assert hecele("trafik") == ["tra", "fik"]


# Sınır değer: tek heceli kelime
def test_tek_hece():
    assert hecele("ev") == ["ev"]
