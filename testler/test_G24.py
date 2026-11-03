"""G24 - liste_ozeti testleri."""
from yardimci import aday_modulu, hata_bekle

liste_ozeti = aday_modulu().liste_ozeti

def test_tek_elemanli_liste():
    sonuc = liste_ozeti([10])
    assert sonuc == {"ortalama": 10.0, "medyan": 10.0, "enb": 10.0, "enk": 10.0}

def test_tek_sayida_eleman_medyan():
    sonuc = liste_ozeti([5, 1, 9, 3, 7])
    assert sonuc == {"ortalama": 5.0, "medyan": 5.0, "enb": 9.0, "enk": 1.0}

def test_cift_sayida_eleman_medyan():
    sonuc = liste_ozeti([1, 2, 3, 4])
    assert sonuc == {"ortalama": 2.5, "medyan": 2.5, "enb": 4.0, "enk": 1.0}

def test_ondalikli_ve_yuvarlama():
    sonuc = liste_ozeti([1.5, 2.5, 5.0])
    assert sonuc == {"ortalama": 3.0, "medyan": 2.5, "enb": 5.0, "enk": 1.5}

def test_negatif_sayilar():
    sonuc = liste_ozeti([-10, -20, -30])
    assert sonuc == {"ortalama": -20.0, "medyan": -20.0, "enb": -10.0, "enk": -30.0}

def test_ayni_elemanlar():
    sonuc = liste_ozeti([4, 4, 4, 4])
    assert sonuc == {"ortalama": 4.0, "medyan": 4.0, "enb": 4.0, "enk": 4.0}

def test_gecersiz_girdi_tipi_str():
    hata_bekle(TypeError, liste_ozeti, "sayilar")

def test_gecersiz_girdi_tipi_int():
    hata_bekle(TypeError, liste_ozeti, 100)

def test_gecersiz_eleman_tipi():
    hata_bekle(TypeError, liste_ozeti, [1, 2, "uc"])

def test_bos_liste_hatasi():
    hata_bekle(ValueError, liste_ozeti, [])

def test_donus_deger_tipleri():
    sonuc = liste_ozeti([1, 2, 3])
    assert isinstance(sonuc, dict)
    for k in ["ortalama", "medyan", "enb", "enk"]:
        assert k in sonuc
        assert isinstance(sonuc[k], float)