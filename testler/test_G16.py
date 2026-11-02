"""G16 - factorial testleri."""
from yardimci import aday_modulu, hata_bekle

factorial = aday_modulu().factorial


def test_factorial_sifir():
    assert factorial(0) == 1


def test_factorial_bir():
    assert factorial(1) == 1


def test_factorial_iki():
    assert factorial(2) == 2


def test_factorial_uc():
    assert factorial(3) == 6


def test_factorial_dort():
    assert factorial(4) == 24


def test_factorial_bes():
    assert factorial(5) == 120


def test_factorial_alti():
    assert factorial(6) == 720


def test_factorial_yedi():
    assert factorial(7) == 5040


def test_factorial_negatif_hata():
    hata_bekle(ValueError, factorial, -1)


def test_factorial_gecersiz_tip_str():
    hata_bekle(TypeError, factorial, "4")


def test_factorial_gecersiz_tip_float():
    hata_bekle(TypeError, factorial, 3.5)