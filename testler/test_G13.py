"""G13 - primes_up_to testleri."""
from yardimci import aday_modulu, hata_bekle

primes_up_to = aday_modulu().primes_up_to


def test_primes_up_to_temel():
    assert primes_up_to(10) == [2, 3, 5, 7]


def test_primes_up_to_sinir_iki():
    assert primes_up_to(2) == [2]


def test_primes_up_to_uc():
    assert primes_up_to(3) == [2, 3]


def test_primes_up_to_yirmi():
    assert primes_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]


def test_primes_up_to_otuz():
    assert primes_up_to(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]


def test_primes_up_to_bir():
    assert primes_up_to(1) == []


def test_primes_up_to_sifir():
    assert primes_up_to(0) == []


def test_primes_up_to_negatif():
    assert primes_up_to(-15) == []


def test_primes_up_to_gecersiz_string():
    hata_bekle(TypeError, primes_up_to, "10")


def test_primes_up_to_gecersiz_float():
    hata_bekle(TypeError, primes_up_to, 10.5)