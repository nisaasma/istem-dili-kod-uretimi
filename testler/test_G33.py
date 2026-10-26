"""G33 - sayiyi_yaziya_cevir testleri.

Türkçenin ince kuralları:
- 100 "yüz", 1000 "bin" (başına "bir" gelmez)
- 1.000.000 "bir milyon" ("bir" gelir)
- 101.000 "yüz bir bin" (bin grubunda "bir" yalnızca tek başınayken düşer)
"""
from yardimci import aday_modulu

sayiyi_yaziya_cevir = aday_modulu().sayiyi_yaziya_cevir


# Normal durumlar
def test_iki_basamakli():
    assert sayiyi_yaziya_cevir(21) == "yirmi bir"


def test_yil():
    assert sayiyi_yaziya_cevir(1984) == "bin dokuz yüz seksen dört"


def test_buyuk_sayi():
    assert sayiyi_yaziya_cevir(5_432_100) == "beş milyon dört yüz otuz iki bin yüz"


# "bir" kuralları
def test_yuz_bir_yuz_degil():
    assert sayiyi_yaziya_cevir(100) == "yüz"


def test_bin_bir_bin_degil():
    assert sayiyi_yaziya_cevir(1000) == "bin"


def test_bin_bir():
    assert sayiyi_yaziya_cevir(1001) == "bin bir"


def test_bir_milyon():
    assert sayiyi_yaziya_cevir(1_000_000) == "bir milyon"


def test_yuz_bir_bin():
    assert sayiyi_yaziya_cevir(101_000) == "yüz bir bin"


def test_bir_milyon_bin():
    assert sayiyi_yaziya_cevir(1_001_000) == "bir milyon bin"


# Sınır değerler
def test_sifir():
    assert sayiyi_yaziya_cevir(0) == "sıfır"


def test_en_buyuk():
    assert sayiyi_yaziya_cevir(999_999_999) == (
        "dokuz yüz doksan dokuz milyon dokuz yüz doksan dokuz bin dokuz yüz doksan dokuz"
    )


def test_ara_sifirlar():
    assert sayiyi_yaziya_cevir(2_000_005) == "iki milyon beş"
