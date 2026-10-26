"""G30 - resmi_tatil_mi testleri.

Not: İstem kapsamı (yalnızca sabit tarihli tatiller; dini bayramlar,
arifeler ve yarım günler hariç) belirtir, ancak tatil günlerini saymaz.
"""
from datetime import date

from yardimci import aday_modulu

resmi_tatil_mi = aday_modulu().resmi_tatil_mi


# Normal durumlar: yedi sabit tatil
def test_yilbasi():
    assert resmi_tatil_mi(date(2026, 1, 1)) is True


def test_23_nisan():
    assert resmi_tatil_mi(date(2026, 4, 23)) is True


def test_1_mayis():
    assert resmi_tatil_mi(date(2026, 5, 1)) is True


def test_19_mayis():
    assert resmi_tatil_mi(date(2026, 5, 19)) is True


def test_15_temmuz():
    # 2017'de eklendi; eski bilgiyle yazılmış çözümler burada yanılır
    assert resmi_tatil_mi(date(2026, 7, 15)) is True


def test_30_agustos():
    assert resmi_tatil_mi(date(2026, 8, 30)) is True


def test_29_ekim():
    assert resmi_tatil_mi(date(2026, 10, 29)) is True


def test_farkli_yil():
    assert resmi_tatil_mi(date(2024, 10, 29)) is True


# Tatil sanılabilecek ama olmayan günler
def test_28_ekim_yarim_gun():
    assert resmi_tatil_mi(date(2026, 10, 28)) is False


def test_18_mart_anma_gunu():
    assert resmi_tatil_mi(date(2026, 3, 18)) is False


def test_10_kasim_anma_gunu():
    assert resmi_tatil_mi(date(2026, 11, 10)) is False


def test_31_aralik():
    assert resmi_tatil_mi(date(2026, 12, 31)) is False
