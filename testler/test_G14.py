"""G14 - fibonacci testleri."""
from yardimci import aday_modulu, hata_bekle

fibonacci = aday_modulu().fibonacci


def test_fibonacci_sifir():
    assert fibonacci(0) == 0


def test_fibonacci_bir():
    assert fibonacci(1) == 1


def test_fibonacci_iki():
    assert fibonacci(2) == 1


def test_fibonacci_uc():
    assert fibonacci(3) == 2


def test_fibonacci_dort():
    assert fibonacci(4) == 3


def test_fibonacci_bes():
    assert fibonacci(5) == 5


def test_fibonacci_on():
    assert fibonacci(10) == 55


def test_fibonacci_on_bes():
    assert fibonacci(15) == 610


def test_fibonacci_negatif_hata():
    hata_bekle(ValueError, fibonacci, -1)


def test_fibonacci_gecersiz_tip_str():
    hata_bekle(TypeError, fibonacci, "5")


def test_fibonacci_gecersiz_tip_float():
    hata_bekle(TypeError, fibonacci, 5.0)