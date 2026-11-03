"""G22 - matris_dondur testleri."""
from yardimci import aday_modulu, hata_bekle

matris_dondur = aday_modulu().matris_dondur

def test_1x1_matris():
    assert matris_dondur([[5]]) == [[5]]

def test_2x2_matris():
    girdi = [
        [1, 2],
        [3, 4]
    ]
    beklenen = [
        [3, 1],
        [4, 2]
    ]
    assert matris_dondur(girdi) == beklenen

def test_3x3_matris():
    girdi = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    beklenen = [
        [7, 4, 1],
        [8, 5, 2],
        [9, 6, 3]
    ]
    assert matris_dondur(girdi) == beklenen

def test_negatif_ve_sifir_elemanlar():
    girdi = [
        [-1, 0],
        [0, -2]
    ]
    beklenen = [
        [0, -1],
        [-2, 0]
    ]
    assert matris_dondur(girdi) == beklenen

def test_orijinal_matris_degismez():
    girdi = [[1, 2], [3, 4]]
    sonuc = matris_dondur(girdi)
    assert sonuc is not girdi
    assert girdi == [[1, 2], [3, 4]]

def test_gecersiz_ana_tip_str():
    hata_bekle(TypeError, matris_dondur, "matris")

def test_gecersiz_ana_tip_int():
    hata_bekle(TypeError, matris_dondur, 123)

def test_gecersiz_satir_tipi():
    hata_bekle(TypeError, matris_dondur, [[1, 2], "satir"])

def test_gecersiz_eleman_tipi_float():
    hata_bekle(TypeError, matris_dondur, [[1, 2], [3, 4.5]])

def test_gecersiz_eleman_tipi_bool():
    hata_bekle(TypeError, matris_dondur, [[1, True], [3, 4]])

def test_bos_matris_hatasi():
    hata_bekle(ValueError, matris_dondur, [])

def test_kare_olmayan_matris_hatasi():
    hata_bekle(ValueError, matris_dondur, [[1, 2, 3], [4, 5, 6]])