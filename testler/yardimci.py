"""Tüm test dosyalarının ortak kullandığı yardımcılar.

Test edilecek kod dosyasının yolu KOD_DOSYASI ortam değişkeninden okunur.
Bu değişkeni betikler/calistir.py otomatik ayarlar.
"""
import importlib.util
import os


def aday_modulu():
    """KOD_DOSYASI'ndaki Python dosyasını modül olarak yükler."""
    yol = os.environ.get("KOD_DOSYASI")
    if not yol:
        raise RuntimeError("KOD_DOSYASI ortam değişkeni ayarlanmamış.")
    spec = importlib.util.spec_from_file_location("aday_kod", yol)
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


def hata_bekle(hata_turu, fonksiyon, *argumanlar):
    """Fonksiyonun belirtilen hatayı fırlatmasını bekler; fırlatmazsa test başarısız olur."""
    try:
        fonksiyon(*argumanlar)
    except hata_turu:
        return
    except Exception as e:
        raise AssertionError(
            f"{hata_turu.__name__} bekleniyordu, {type(e).__name__} geldi"
        ) from e
    raise AssertionError(f"{hata_turu.__name__} bekleniyordu, hiç hata gelmedi")
