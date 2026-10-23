"""calistir.py tarafından ayrı bir süreçte çalıştırılır. Elle çalıştırmana gerek yok.

Kullanım:
  python _kosucu.py import <fonksiyon_adi>
  python _kosucu.py test <test_dosyasi>

Test edilecek kodun yolu KOD_DOSYASI ortam değişkeninden okunur.
Sonuç, stdout'a SONUC: ile başlayan tek bir JSON satırı olarak yazılır.
"""
import contextlib
import importlib.util
import io
import json
import os
import sys
import traceback


def sonuc_yaz(veri):
    sys.__stdout__.write("SONUC:" + json.dumps(veri, ensure_ascii=False) + "\n")
    sys.__stdout__.flush()


def kisa_hata(e):
    return f"{type(e).__name__}: {e}"[:300]


def import_kontrol(fonksiyon_adi):
    yol = os.environ["KOD_DOSYASI"]
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            spec = importlib.util.spec_from_file_location("aday_kod", yol)
            modul = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(modul)
    except BaseException as e:  # input() vb. -> EOFError, SystemExit dahil
        sonuc_yaz({"import_ok": False, "fonksiyon_var": False, "hata": kisa_hata(e)})
        return
    var = callable(getattr(modul, fonksiyon_adi, None))
    sonuc_yaz({"import_ok": True, "fonksiyon_var": var, "hata": "" if var else f"'{fonksiyon_adi}' bulunamadı"})


def testleri_calistir(test_dosyasi):
    test_klasoru = os.path.dirname(os.path.abspath(test_dosyasi))
    sys.path.insert(0, test_klasoru)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            spec = importlib.util.spec_from_file_location("test_modulu", test_dosyasi)
            modul = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(modul)
    except BaseException as e:
        sonuc_yaz({"gecen": 0, "toplam": 0, "hatalar": [f"test dosyası yüklenemedi: {kisa_hata(e)}"]})
        return

    testler = [(ad, f) for ad, f in vars(modul).items() if ad.startswith("test_") and callable(f)]
    gecen, hatalar = 0, []
    for ad, fonk in testler:
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                fonk()
            gecen += 1
        except AssertionError as e:
            mesaj = str(e)[:200]
            hatalar.append(f"{ad}: başarısız" + (f" ({mesaj})" if mesaj else ""))
        except BaseException as e:
            hatalar.append(f"{ad}: {kisa_hata(e)}")
    sonuc_yaz({"gecen": gecen, "toplam": len(testler), "hatalar": hatalar})


if __name__ == "__main__":
    mod, arguman = sys.argv[1], sys.argv[2]
    try:
        if mod == "import":
            import_kontrol(arguman)
        else:
            testleri_calistir(arguman)
    except Exception:
        traceback.print_exc()
        sys.exit(1)
