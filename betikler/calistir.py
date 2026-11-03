"""Üretilen kodları test eder ve sonuçları sonuclar/sonuclar.csv dosyasına yazar.

Kullanım (proje ana klasöründen):
  python betikler/calistir.py                 -> uretilen_kodlar/ içindeki TÜM kodları test eder, CSV'yi yeniden yazar
  python betikler/calistir.py --referans      -> referans çözümlerin testleri geçtiğini kontrol eder
  python betikler/calistir.py DOSYA.py        -> tek bir üretilen kodu test eder (CSV'ye yazmaz)

Üretilen kod dosyalarının adı şu biçimde olmalı:  <model>_<gorevno>_<dil>.py
  örnek: model2_G01_tr.py , model2_G01_en.py

Model sürümü ve tarih, uretilen_kodlar/modeller.csv dosyasından okunur ve sonuç tablosuna eklenir.
"""
import csv
import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ANA_KLASOR = Path(__file__).resolve().parent.parent
GOREVLER = ANA_KLASOR / "gorevler"
REFERANS = ANA_KLASOR / "referans"
URETILEN = ANA_KLASOR / "uretilen_kodlar"
SONUC_CSV = ANA_KLASOR / "sonuclar" / "sonuclar.csv"
MODELLER_CSV = URETILEN / "modeller.csv"
KOSUCU = Path(__file__).resolve().parent / "_kosucu.py"

IMPORT_ZAMAN_SINIRI = 10  # saniye
TEST_ZAMAN_SINIRI = 20    # saniye

SUTUNLAR = [
    "model", "model_surumu", "hesap_turu", "uretim_tarihi", "gorev_no", "dil", "dosya",
    "sozdizimi_ok", "import_ok", "fonksiyon_var",
    "gecen_test", "toplam_test", "tamami_gecti",
    "hata_turu", "hata_detay", "calistirma_tarihi",
]


def model_bilgileri():
    """uretilen_kodlar/modeller.csv -> {"model2": {"model_surumu": ..., "hesap_turu": ..., "uretim_tarihi": ...}}"""
    if not MODELLER_CSV.exists():
        return {}
    with open(MODELLER_CSV, encoding="utf-8-sig", newline="") as f:
        return {satir["model"].strip(): satir for satir in csv.DictReader(f) if satir.get("model")}


def gorev_bilgisi(gorev_no):
    yol = GOREVLER / f"{gorev_no}.json"
    with open(yol, encoding="utf-8") as f:
        return json.load(f)


def kosucuyu_calistir(mod, arguman, kod_dosyasi, zaman_siniri):
    ortam = dict(os.environ, KOD_DOSYASI=str(kod_dosyasi), PYTHONIOENCODING="utf-8")
    try:
        p = subprocess.run(
            [sys.executable, str(KOSUCU), mod, str(arguman)],
            env=ortam, cwd=str(ANA_KLASOR), stdin=subprocess.DEVNULL,
            capture_output=True, text=True, encoding="utf-8", errors="replace",
            timeout=zaman_siniri,
        )
    except subprocess.TimeoutExpired:
        return None  # zaman aşımı
    for satir in p.stdout.splitlines():
        if satir.startswith("SONUC:"):
            return json.loads(satir[len("SONUC:"):])
    return {"hata": "çalıştırıcı sonuç döndürmedi: " + p.stderr.strip()[-300:]}


def kodu_test_et(kod_dosyasi, gorev_no):
    """Tek bir kod dosyasını 3 adımda test eder: sözdizimi -> import -> testler."""
    gorev = gorev_bilgisi(gorev_no)
    s = {"sozdizimi_ok": False, "import_ok": False, "fonksiyon_var": False,
         "gecen_test": 0, "toplam_test": 0, "tamami_gecti": False,
         "hata_turu": "", "hata_detay": ""}

    # 1) Sözdizimi (derlenebilirlik) kontrolü - kod çalıştırılmaz
    try:
        kaynak = Path(kod_dosyasi).read_text(encoding="utf-8")
        compile(kaynak, str(kod_dosyasi), "exec")
        s["sozdizimi_ok"] = True
    except (SyntaxError, ValueError, UnicodeDecodeError) as e:
        s.update(hata_turu="sozdizimi_hatasi", hata_detay=f"{type(e).__name__}: {e}"[:300])
        return s

    # 2) Import ve fonksiyon adı kontrolü
    r = kosucuyu_calistir("import", gorev["fonksiyon_adi"], kod_dosyasi, IMPORT_ZAMAN_SINIRI)
    if r is None:
        s.update(hata_turu="zaman_asimi", hata_detay="import sırasında zaman aşımı")
        return s
    s["import_ok"] = r.get("import_ok", False)
    s["fonksiyon_var"] = r.get("fonksiyon_var", False)
    if not s["import_ok"]:
        s.update(hata_turu="import_hatasi", hata_detay=r.get("hata", ""))
        return s
    if not s["fonksiyon_var"]:
        s.update(hata_turu="fonksiyon_bulunamadi", hata_detay=r.get("hata", ""))
        return s

    # 3) Testler
    test_dosyasi = ANA_KLASOR / gorev["test_dosyasi"]
    r = kosucuyu_calistir("test", test_dosyasi, kod_dosyasi, TEST_ZAMAN_SINIRI)
    if r is None:
        s.update(hata_turu="zaman_asimi", hata_detay="testler sırasında zaman aşımı")
        return s
    s["gecen_test"] = r.get("gecen", 0)
    s["toplam_test"] = r.get("toplam", 0)
    s["tamami_gecti"] = s["toplam_test"] > 0 and s["gecen_test"] == s["toplam_test"]
    if not s["tamami_gecti"]:
        s["hata_turu"] = "test_basarisiz"
        s["hata_detay"] = " | ".join(r.get("hatalar", []) or [r.get("hata", "")])[:500]
    return s


def dosya_adini_coz(yol):
    """'model2_G01_tr.py' -> ('model2', 'G01', 'tr')"""
    parcalar = Path(yol).stem.rsplit("_", 2)
    if len(parcalar) != 3 or parcalar[2] not in ("tr", "en"):
        raise ValueError(f"Dosya adı '<model>_<gorevno>_<dil>.py' biçiminde değil: {Path(yol).name}")
    return parcalar[0], parcalar[1], parcalar[2]


def ozet_yaz(etiket, s):
    durum = "GEÇTİ" if s["tamami_gecti"] else f"KALDI ({s['hata_turu']})"
    print(f"{etiket:<28} {s['gecen_test']}/{s['toplam_test']} test  {durum}")
    if s["hata_detay"]:
        print(f"    -> {s['hata_detay']}")


def referanslari_kontrol_et():
    dosyalar = sorted(REFERANS.glob("G*.py"))
    if not dosyalar:
        print("referans/ klasöründe dosya yok.")
        return
    hepsi_tamam = True
    for yol in dosyalar:
        s = kodu_test_et(yol, yol.stem)
        ozet_yaz(f"referans/{yol.name}", s)
        hepsi_tamam &= s["tamami_gecti"]
    print("\nTüm referans çözümler testleri geçiyor." if hepsi_tamam
          else "\nDİKKAT: Bazı referans çözümler testleri geçmiyor. Önce testleri veya çözümü düzelt.")


def hepsini_calistir():
    dosyalar = sorted(p for p in URETILEN.glob("*.py"))
    if not dosyalar:
        print("uretilen_kodlar/ klasöründe test edilecek .py dosyası yok.")
        return
    tarih = datetime.now().strftime("%Y-%m-%d %H:%M")
    modeller = model_bilgileri()
    eksik_modeller = set()
    satirlar = []
    for yol in dosyalar:
        try:
            model, gorev_no, dil = dosya_adini_coz(yol)
        except ValueError as e:
            print(f"ATLANDI: {e}")
            continue
        s = kodu_test_et(yol, gorev_no)
        ozet_yaz(yol.name, s)
        bilgi = modeller.get(model, {})
        if not bilgi:
            eksik_modeller.add(model)
        satirlar.append({"model": model,
                         "model_surumu": bilgi.get("model_surumu", ""),
                         "hesap_turu": bilgi.get("hesap_turu", ""),
                         "uretim_tarihi": bilgi.get("uretim_tarihi", ""),
                         "gorev_no": gorev_no, "dil": dil, "dosya": yol.name,
                         **s, "calistirma_tarihi": tarih})

    SONUC_CSV.parent.mkdir(exist_ok=True)
    # utf-8-sig: Excel'de Türkçe karakterler doğru görünsün diye
    with open(SONUC_CSV, "w", newline="", encoding="utf-8-sig") as f:
        yazici = csv.DictWriter(f, fieldnames=SUTUNLAR)
        yazici.writeheader()
        yazici.writerows(satirlar)
    if eksik_modeller:
        print(f"\nUYARI: Şu modellerin sürüm/tarih bilgisi uretilen_kodlar/modeller.csv dosyasında yok: "
              f"{', '.join(sorted(eksik_modeller))}")
    gecen = sum(r["tamami_gecti"] for r in satirlar)
    print(f"\n{len(satirlar)} kod test edildi, {gecen} tanesi tüm testleri geçti.")
    print(f"Sonuçlar: {SONUC_CSV.relative_to(ANA_KLASOR)}")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        hepsini_calistir()
    elif sys.argv[1] == "--referans":
        referanslari_kontrol_et()
    else:
        yol = Path(sys.argv[1]).resolve()
        _, gorev_no, _ = dosya_adini_coz(yol)
        ozet_yaz(yol.name, kodu_test_et(yol, gorev_no))
