"""G17 - euclidean_distance testleri."""
from yardimci import aday_modulu, hata_bekle

euclidean_distance = aday_modulu().euclidean_distance


def test_euclidean_distance_uc_dort_bes():
    assert euclidean_distance((0, 0), (3, 4)) == 5.0


def test_euclidean_distance_orijin_ayni_nokta():
    assert euclidean_distance((0, 0), (0, 0)) == 0.0


def test_euclidean_distance_ayni_noktalar():
    assert euclidean_distance((2.5, 3.5), (2.5, 3.5)) == 0.0


def test_euclidean_distance_ondalikli_yuvarlama():
    assert euclidean_distance((0, 0), (1, 1)) == 1.41


def test_euclidean_distance_negatif_koordinatlar():
    assert euclidean_distance((-1, -1), (-4, -5)) == 5.0


def test_euclidean_distance_yatay_uzaklik():
    assert euclidean_distance((1, 5), (6, 5)) == 5.0


def test_euclidean_distance_dikey_uzaklik():
    assert euclidean_distance((3, 2), (3, 8)) == 6.0


def test_euclidean_distance_gecersiz_liste_girdisi():
    hata_bekle(TypeError, euclidean_distance, [0, 0], (3, 4))


def test_euclidean_distance_gecersiz_boyut():
    hata_bekle(TypeError, euclidean_distance, (0, 0, 0), (3, 4))


def test_euclidean_distance_gecersiz_icerik_tipi():
    hata_bekle(TypeError, euclidean_distance, ("0", 0), (3, 4))