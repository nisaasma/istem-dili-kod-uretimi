"""G19 - is_valid_parentheses testleri."""
from yardimci import aday_modulu, hata_bekle

is_valid_parentheses = aday_modulu().is_valid_parentheses


def test_is_valid_parentheses_tekli_cift():
    assert is_valid_parentheses("()") is True


def test_is_valid_parentheses_sirali_farkli_turler():
    assert is_valid_parentheses("()[]{}") is True


def test_is_valid_parentheses_ic_ice_karisik():
    assert is_valid_parentheses("{[()]}") is True


def test_is_valid_parentheses_bos_string():
    assert is_valid_parentheses("") is True


def test_is_valid_parentheses_yanlis_eslesme():
    assert is_valid_parentheses("(]") is False


def test_is_valid_parentheses_capraz_kapanma():
    assert is_valid_parentheses("([)]") is False


def test_is_valid_parentheses_sadece_acilis():
    assert is_valid_parentheses("(((") is False


def test_is_valid_parentheses_sadece_kapanis():
    assert is_valid_parentheses(")") is False


def test_is_valid_parentheses_tek_sayida_karakter():
    assert is_valid_parentheses("()(") is False


def test_is_valid_parentheses_gecersiz_tip():
    hata_bekle(TypeError, is_valid_parentheses, 123)