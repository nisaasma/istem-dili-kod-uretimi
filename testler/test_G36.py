"""G36 - ascii_yap testleri.

Not: Yaygın bir yöntem olan unicodedata.normalize("NFKD") + ASCII'ye çevirme,
"ı" harfini dönüştüremez (ı'nın ayrıştırılabilir bir aksanı yoktur) ve
genellikle siler. Testler bu hatayı yakalar.
"""
from yardimci import aday_modulu

ascii_yap = aday_modulu().ascii_yap


# Normal durumlar
def test_kucuk_harfler():
    assert ascii_yap("çğıöşü") == "cgiosu"


def test_buyuk_harfler():
    assert ascii_yap("ÇĞİÖŞÜ") == "CGIOSU"


def test_isim():
    assert ascii_yap("Şükrü Öztürk") == "Sukru Ozturk"


# Noktasız ı ve noktalı İ
def test_noktasiz_ı():
    assert ascii_yap("ılık") == "ilik"


def test_ı_ve_ş_birlikte():
    assert ascii_yap("Işık Çağ") == "Isik Cag"


def test_buyuk_noktali_İ():
    assert ascii_yap("İstanbul") == "Istanbul"


def test_buyuk_noktasiz_I():
    # "I" zaten ASCII; değişmemeli, "ı" ise "i" olmalı
    assert ascii_yap("Iğdır") == "Igdir"


# Değişmemesi gerekenler
def test_ascii_metin_degismez():
    assert ascii_yap("abc XYZ 123 -_.!") == "abc XYZ 123 -_.!"


def test_bos_metin():
    assert ascii_yap("") == ""
