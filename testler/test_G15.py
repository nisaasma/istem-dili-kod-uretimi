"""G15 - digit_sum testleri."""
from yardimci import aday_modulu, hata_bekle

digit_sum = aday_modulu().digit_sum


def test_digit_sum_pozitif_uc_basamak():
    assert digit_sum(123) == 6


def test_digit_sum_pozitif_dort_basamak():
    assert digit_sum(4056) == 15


def test_digit_sum_tek_basamak():
    assert digit_sum(7) == 7


def test_digit_sum_sifir():
    assert digit_sum(0) == 0


def test_digit_sum_negatif_sayi():
    assert digit_sum(-123) == 6


def test_digit_sum_negatif_tek_basamak():
    assert digit_sum(-9) == 9


def test_digit_sum_sifirlarla_dolu():
    assert digit_sum(10000) == 1


def test_digit_sum_buyuk_sayi():
    assert digit_sum(99999) == 45


def test_digit_sum_gecersiz_str():
    hata_bekle(TypeError, digit_sum, "123")


def test_digit_sum_gecersiz_float():
    hata_bekle(TypeError, digit_sum, 12.34)