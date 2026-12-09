"""Gemini deneyini (36 görev x 2 dil = 72 istem) kurallara uygun ve hatasız yürütmek için yardımcı.

Kullanım (proje ana klasöründen):
  python betikler/gemini_deney.py

Ne yapar?
  - İstemleri istem_kurallari.md'deki sırayla verir: tek numaralı görevde önce TR, çift numaralıda önce EN.
  - Sıradaki istemi JSON'dan olduğu gibi panoya kopyalar (elle kopyalama hatası olmaz).
  - Sen Gemini'deki ilk Python kod kutusunun "kopyala" düğmesine basıp Enter'a basınca,
    panodaki kodu HİÇ DEĞİŞTİRMEDEN uretilen_kodlar/gemini_GXX_dil.py dosyasına kaydeder.
  - Her istemi tarih/saatle uretilen_kodlar/gemini_deney_kaydi.csv dosyasına yazar.
  - Daha önce kaydedilmiş dosyaları atlar: istediğin zaman çıkıp sonra kaldığın yerden devam edebilirsin.
  - Model sürümü, hesap türü ve tarih aralığını modeller.csv'deki "gemini" satırına yazar.

Bu betik modele hiçbir şey göndermez; istemleri sen Gemini'nin web arayüzüne kendin yapıştırırsın.
"""
import csv
import json
import os
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

MODEL = "gemini"
ANA_KLASOR = Path(__file__).resolve().parent.parent
GOREVLER = ANA_KLASOR / "gorevler"
URETILEN = ANA_KLASOR / "uretilen_kodlar"
KAYIT_CSV = URETILEN / f"{MODEL}_deney_kaydi.csv"
MODELLER_CSV = URETILEN / "modeller.csv"
KAYIT_SUTUNLARI = ["sira", "gorev_no", "dil", "dosya", "tarih_saat", "model_surumu",
                   "hesap_turu", "tekrar_soruldu", "kod_kutusu_var", "not"]

# Testlerde gerçek panonun yerine kullanılır (yalnızca geliştirme için).
SAHTE_PANO = os.environ.get("SAHTE_PANO")


# ---------------------------------------------------------------- pano (Windows)
def _ps(komut):
    return subprocess.run(["powershell", "-NoProfile", "-Command", komut],
                          capture_output=True, text=True, encoding="utf-8", errors="replace")


def panoya_kopyala(metin):
    if SAHTE_PANO:
        Path(SAHTE_PANO).write_text(metin, encoding="utf-8")
        return True
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
        f.write(metin)
        gecici = f.name
    try:
        p = _ps(f"[IO.File]::ReadAllText('{gecici}', [Text.Encoding]::UTF8) | Set-Clipboard")
        return p.returncode == 0
    except FileNotFoundError:
        return False
    finally:
        os.remove(gecici)


def panodan_oku():
    """Panodaki metni karakteri karakterine döndürür (BOM eklemeden)."""
    if SAHTE_PANO:
        return Path(SAHTE_PANO).read_text(encoding="utf-8")
    gecici = Path(tempfile.gettempdir()) / "gemini_pano.txt"
    p = _ps("$m = Get-Clipboard -Raw; if ($m -eq $null) { $m = '' }; "
            f"[IO.File]::WriteAllText('{gecici}', $m, (New-Object Text.UTF8Encoding $false))")
    if p.returncode != 0:
        raise RuntimeError(p.stderr.strip())
    metin = gecici.read_text(encoding="utf-8")
    gecici.unlink()
    return metin


# ---------------------------------------------------------------- yardımcılar
def istem_sirasi():
    """[(gorev_no, dil, istem), ...]  tek numara: tr->en, çift numara: en->tr"""
    sira = []
    for yol in sorted(GOREVLER.glob("G*.json")):
        gorev = json.loads(yol.read_text(encoding="utf-8"))
        no = int(gorev["gorev_no"][1:])
        diller = ("tr", "en") if no % 2 == 1 else ("en", "tr")
        for dil in diller:
            sira.append((gorev["gorev_no"], dil, gorev[f"istem_{dil}"]))
    return sira


def kayitlari_oku():
    if not KAYIT_CSV.exists():
        return []
    with open(KAYIT_CSV, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def kayit_ekle(satir):
    yeni = not KAYIT_CSV.exists()
    with open(KAYIT_CSV, "a", encoding="utf-8-sig" if yeni else "utf-8", newline="") as f:
        yazici = csv.DictWriter(f, fieldnames=KAYIT_SUTUNLARI)
        if yeni:
            yazici.writeheader()
        yazici.writerow(satir)


def modeller_csv_guncelle(model_surumu, hesap_turu, notlar):
    """modeller.csv'deki gemini satırını yazar/günceller; diğer satırlara dokunmaz."""
    kayitlar = kayitlari_oku()
    tarihler = sorted(k["tarih_saat"][:10] for k in kayitlar)
    if tarihler:
        uretim = tarihler[0] if tarihler[0] == tarihler[-1] else f"{tarihler[0]} / {tarihler[-1]}"
    else:
        uretim = ""
    tekrarlar = [f"{k['gorev_no']}_{k['dil']}" for k in kayitlar if k["tekrar_soruldu"] == "evet"]
    kod_yok = [f"{k['gorev_no']}_{k['dil']}" for k in kayitlar if k["kod_kutusu_var"] == "hayır"]
    not_parcalari = [notlar] if notlar else []
    if tekrarlar:
        not_parcalari.append("teknik sorun nedeniyle bir kez tekrar sorulan: " + " ".join(tekrarlar))
    if kod_yok:
        not_parcalari.append("kod kutusu olmayan (cevabın tamamı kaydedildi): " + " ".join(kod_yok))

    sutunlar = ["model", "model_surumu", "hesap_turu", "uretim_tarihi", "sorumlu", "notlar"]
    satirlar = []
    if MODELLER_CSV.exists():
        with open(MODELLER_CSV, encoding="utf-8-sig", newline="") as f:
            okuyucu = csv.DictReader(f)
            sutunlar = okuyucu.fieldnames or sutunlar
            satirlar = list(okuyucu)
    # Eski yer tutucu "model2" satırını (Nisa Nur'un) gemini satırına dönüştür.
    satirlar = [s for s in satirlar if s.get("model") != "model2"]
    satirlar = [s for s in satirlar if s.get("model") != MODEL]
    satirlar.append({"model": MODEL, "model_surumu": model_surumu, "hesap_turu": hesap_turu,
                     "uretim_tarihi": uretim, "sorumlu": "Nisa Nur", "notlar": "; ".join(not_parcalari)})
    with open(MODELLER_CSV, "w", encoding="utf-8", newline="") as f:
        yazici = csv.DictWriter(f, fieldnames=sutunlar)
        yazici.writeheader()
        yazici.writerows(satirlar)


def sor(mesaj):
    try:
        return input(mesaj)
    except EOFError:
        return "q"


# ---------------------------------------------------------------- ana akış
def main():
    URETILEN.mkdir(exist_ok=True)
    kayitlar = kayitlari_oku()
    if kayitlar:
        model_surumu = kayitlar[-1]["model_surumu"]
        hesap_turu = kayitlar[-1]["hesap_turu"]
        print(f"Kayıtlı ayarlar: model sürümü = {model_surumu} | hesap türü = {hesap_turu}")
        if sor("Bunlar hâlâ doğru mu? (Enter = evet, h = hayır): ").strip().lower() == "h":
            kayitlar = []
    if not kayitlar:
        model_surumu = sor("Gemini'de seçili modelin adı (ekranda göründüğü gibi, ör. model seçicideki ad): ").strip()
        hesap_turu = sor("Hesap türü (ücretsiz / ücretli): ").strip()

    sira = istem_sirasi()
    toplam = len(sira)
    for i, (gorev_no, dil, istem) in enumerate(sira, start=1):
        dosya = URETILEN / f"{MODEL}_{gorev_no}_{dil}.py"
        if dosya.exists():
            continue

        print("\n" + "=" * 70)
        print(f"[{i}/{toplam}]  {gorev_no}  {'TÜRKÇE' if dil == 'tr' else 'İNGİLİZCE'}  ->  {dosya.name}")
        print("=" * 70)
        print(istem)
        print("-" * 70)
        if not panoya_kopyala(istem):
            print("UYARI: Panoya kopyalanamadı. Yukarıdaki istemi JSON dosyasından elle kopyala.")
        print("1) Gemini'de YENİ bir sohbet aç.")
        print("2) Ctrl+V ile yapıştır, HİÇBİR ŞEY EKLEMEDEN gönder.")
        print("3) Cevaptaki İLK Python kod kutusunun 'kopyala' düğmesine bas.")
        print("   Enter = kodu kopyaladım | y = cevapta kod kutusu yok | t = teknik sorun | q = çık")

        tekrar = "hayır"
        kod_kutusu = "evet"
        notu = ""
        while True:
            secim = sor("> ").strip().lower()
            if secim == "q":
                print("Çıkıldı. Tekrar çalıştırınca kaldığın yerden devam eder.")
                modeller_csv_guncelle(model_surumu, hesap_turu, "")
                return
            if secim == "t":
                if tekrar == "evet":
                    print("Bu istem zaten bir kez tekrar soruldu; kurala göre bir daha sorulmaz.")
                    print("Gelen cevabı kaydet (Enter) ya da kod yoksa 'y' yaz.")
                    continue
                notu = sor("Teknik sorun neydi? (ör. cevap yarıda kesildi): ").strip()
                tekrar = "evet"
                panoya_kopyala(istem)
                print("İstem yeniden panoda. YENİ bir sohbette BİR KEZ daha sor, sonra kod kutusunu kopyalayıp Enter'a bas.")
                continue
            if secim == "y":
                kod_kutusu = "hayır"
                print("Cevabın TAMAMINI kopyala (Gemini'nin cevap altındaki 'kopyala' düğmesi), sonra Enter'a bas.")
                sor("> ")
            metin = panodan_oku()
            if metin.strip() == istem.strip():
                print("Panoda hâlâ istemin kendisi var; önce Gemini'nin cevabındaki kodu kopyala, sonra Enter'a bas.")
                kod_kutusu = "evet"
                continue
            if not metin.strip():
                print("Pano boş görünüyor. Kodu kopyalayıp tekrar Enter'a bas.")
                continue
            break

        # Kod HİÇ değiştirilmeden kaydedilir.
        with open(dosya, "w", encoding="utf-8", newline="") as f:
            f.write(metin)
        kayit_ekle({"sira": i, "gorev_no": gorev_no, "dil": dil, "dosya": dosya.name,
                    "tarih_saat": datetime.now().strftime("%Y-%m-%d %H:%M"),
                    "model_surumu": model_surumu, "hesap_turu": hesap_turu,
                    "tekrar_soruldu": tekrar, "kod_kutusu_var": kod_kutusu, "not": notu})
        print(f"Kaydedildi: uretilen_kodlar/{dosya.name}")

    modeller_csv_guncelle(model_surumu, hesap_turu, "")
    print(f"\nBitti! {toplam} istemin hepsi kaydedildi. Kayıt: uretilen_kodlar/{KAYIT_CSV.name}")


if __name__ == "__main__":
    sys.exit(main())
