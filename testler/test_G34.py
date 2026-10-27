"""G34 - cogul_yap testleri.

Kural: Çoğul eki (-lar / -ler) kelimenin son ünlüsüne uyar (büyük ünlü uyumu).
İstisna: Sonu ince okunan ünsüzle biten bazı alıntı kelimeler, son ünlüsü
kalın olduğu halde -ler alır (saat -> saatler).
"""
from yardimci import aday_modulu

cogul_yap = aday_modulu().cogul_yap


# Kalın ünlüyle biten kelimeler -> -lar
def test_a():
    assert cogul_yap("kitap") == "kitaplar"


def test_ı():
    assert cogul_yap("kız") == "kızlar"


def test_o():
    assert cogul_yap("okul") == "okullar"


def test_u():
    assert cogul_yap("kuş") == "kuşlar"


# İnce ünlüyle biten kelimeler -> -ler
def test_e():
    assert cogul_yap("ev") == "evler"


def test_i():
    assert cogul_yap("dil") == "diller"


def test_ö():
    assert cogul_yap("göz") == "gözler"


def test_ü():
    assert cogul_yap("gül") == "güller"


# Ek SON ünlüye uyar, ilk ünlüye değil
def test_son_unlu_ince():
    assert cogul_yap("otobüs") == "otobüsler"


def test_son_unlu_kalin():
    assert cogul_yap("bilgisayar") == "bilgisayarlar"


# Ünlüyle biten kelime
def test_unluyle_biten():
    assert cogul_yap("araba") == "arabalar"


# İstisnalar: son ünlü kalın ama ek ince
def test_istisna_saat():
    assert cogul_yap("saat") == "saatler"


def test_istisna_harf():
    assert cogul_yap("harf") == "harfler"


def test_istisna_kalp():
    assert cogul_yap("kalp") == "kalpler"


def test_istisna_gol():
    assert cogul_yap("gol") == "goller"
