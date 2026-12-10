"""Deney yardımcısı: istemleri sırayla panoya kopyalar, modelin cevabından kodu ayıklayıp kaydeder.

Kullanım (proje ana klasöründen, Mac terminalinde):
  python3 betikler/deney_yardimci.py chatgpt "ChatGPT (GPT-x, arayüzde görünen ad)" "ücretsiz"

Her adımda:
  1. İstem panoya kopyalanır. ChatGPT'de YENİ bir geçici sohbet açıp yapıştır (Cmd+V) ve gönder.
  2. Cevap bitince cevabın altındaki "Kopyala" düğmesine bas.
  3. Terminale dönüp Enter'a bas. Betik panodaki cevaptan ilk kod bloğunu alır ve kaydeder.

Yarıda bırakırsan tekrar çalıştır: kaydedilmiş görevleri atlar, kaldığın yerden devam eder.
Kurallar (istem_kurallari.md): istem değiştirilmez, kod düzeltilmez, kod hatalı olsa da tekrar sorulmaz.
"""
import csv
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ANA = Path(__file__).resolve().parent.parent
GOREVLER = ANA / "gorevler"
URETILEN = ANA / "uretilen_kodlar"
ALANLAR = ["sira", "gorev_no", "dil", "dosya", "tarih_saat", "model_surumu",
           "hesap_turu", "tekrar_soruldu", "kod_kutusu_var", "not"]


def panoya_yaz(metin):
    subprocess.run(["pbcopy"], input=metin.encode("utf-8"), check=True)


def panodan_oku():
    return subprocess.run(["pbpaste"], capture_output=True, check=True).stdout.decode("utf-8")


def ilk_kod_blogu(cevap):
    """Cevaptaki ilk ``` kod bloğunu döndürür: (kod, kod_kutusu_var, blok_sayisi)."""
    bloklar = re.findall(r"```[ \t]*([A-Za-z0-9_+-]*)[^\n]*\n(.*?)```", cevap, flags=re.S)
    if not bloklar:
        return cevap, False, 0
    for dil, kod in bloklar:          # önce Python olarak işaretlenmiş ilk blok
        if dil.lower() in ("python", "py", "python3"):
            return kod, True, len(bloklar)
    return bloklar[0][1], True, len(bloklar)


def sira_listesi():
    """Tek numaralı görevlerde önce TR, çift numaralılarda önce EN."""
    sira = []
    for yol in sorted(GOREVLER.glob("G*.json")):
        no = int(yol.stem[1:])
        diller = ("tr", "en") if no % 2 == 1 else ("en", "tr")
        sira += [(yol.stem, dil) for dil in diller]
    return sira


def main():
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(1)
    model, surum, hesap = sys.argv[1], sys.argv[2], sys.argv[3]
    kayit = URETILEN / f"{model}_deney_kaydi.csv"
    yeni_dosya = not kayit.exists()
    satir_no = 0 if yeni_dosya else sum(1 for _ in open(kayit, encoding="utf-8-sig")) - 1

    is_listesi = [(g, d) for g, d in sira_listesi()
                  if not (URETILEN / f"{model}_{g}_{d}.py").exists()]
    print(f"Kalan istem: {len(is_listesi)} / 72\n")

    with open(kayit, "a", newline="", encoding="utf-8-sig" if yeni_dosya else "utf-8") as f:
        yazici = csv.DictWriter(f, fieldnames=ALANLAR)
        if yeni_dosya:
            yazici.writeheader()
        for i, (gorev, dil) in enumerate(is_listesi, 1):
            istem = json.loads((GOREVLER / f"{gorev}.json").read_text(encoding="utf-8"))[f"istem_{dil}"]
            panoya_yaz(istem)
            print("=" * 60)
            print(f"[{i}/{len(is_listesi)}]  {gorev}  {dil.upper()}   -> istem panoda")
            print("Yeni geçici sohbet aç, Cmd+V ile yapıştır, gönder.")
            while True:
                input("Cevabı 'Kopyala' ile kopyaladıktan sonra Enter'a bas... ")
                cevap = panodan_oku()
                if cevap.strip() == istem.strip():
                    print("  ! Panoda hâlâ istem var. Önce modelin cevabını kopyala.")
                    continue
                kod, var, adet = ilk_kod_blogu(cevap)
                print("  --- kaydedilecek kodun ilk satırları ---")
                print("  " + "\n  ".join(kod.strip().splitlines()[:4]))
                if not var:
                    print("  ! Kod bloğu bulunamadı, cevabın tamamı kaydedilecek.")
                if adet > 1:
                    print(f"  ! Cevapta {adet} kod bloğu var; istenen fonksiyon ilk blokta mı kontrol et.")
                onay = input("  Doğru mu? [Enter = kaydet / t = tekrar kopyala] ").strip().lower()
                if onay != "t":
                    break
            tekrar = input("  Teknik sorun yüzünden tekrar soruldu mu? [e/H] ").strip().lower() == "e"
            notu = input("  Not (yoksa Enter; ör. 'kod çalıştırma aracını kullandı'): ").strip()
            dosya = f"{model}_{gorev}_{dil}.py"
            (URETILEN / dosya).write_text(kod, encoding="utf-8")
            satir_no += 1
            yazici.writerow({"sira": satir_no, "gorev_no": gorev, "dil": dil, "dosya": dosya,
                             "tarih_saat": datetime.now().strftime("%Y-%m-%d %H:%M"),
                             "model_surumu": surum, "hesap_turu": hesap,
                             "tekrar_soruldu": "evet" if tekrar else "hayır",
                             "kod_kutusu_var": "evet" if var else "hayır", "not": notu})
            f.flush()
            print(f"  Kaydedildi: {dosya}\n")
    print("Bitti. 'python3 betikler/calistir.py' ile testleri, sonra git add/commit/push.")


if __name__ == "__main__":
    main()
