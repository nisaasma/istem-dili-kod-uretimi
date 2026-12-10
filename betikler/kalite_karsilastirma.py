"""TR ve EN istemlerle üretilen kodların kalite metriklerini karşılaştırır (AS3 / kod kalitesi).

Girdi : sonuclar/kalite_sonuclari.csv   (betikler/kalite_olcum.py çıktısı)
Çıktı : sonuclar/kalite_karsilastirma.csv

Kullanım (proje ana klasöründen):
    python betikler/kalite_karsilastirma.py

Yöntem:
- Aynı görevin TR ve EN kodu eşleştirilir (eşli tasarım).
- Her grup (model, görev kategorisi) ve her metrik için TR/EN ortalama ve medyanı,
  TR>EN / TR<EN / eşit görev sayısı ve Wilcoxon işaretli sıra testi p değeri yazılır.
- Kategori: G01-G24 "genel", G25-G36 "turkiye".
- Model başına birden çok test yapıldığı için p değerleri çoklu karşılaştırma
  düzeltmesi olmadan raporlanır; yorumlarken Bonferroni vb. dikkate alınmalıdır.

Gerekli paket: scipy  (python -m pip install scipy)
"""
import csv
import statistics
from collections import defaultdict
from pathlib import Path

from scipy.stats import wilcoxon

ANA = Path(__file__).resolve().parent.parent
GIRDI = ANA / "sonuclar" / "kalite_sonuclari.csv"
CIKTI = ANA / "sonuclar" / "kalite_karsilastirma.csv"
METRIKLER = ["pylint_puani", "maks_cc", "sloc", "yorum_satiri"]


def kategori(gorev_no):
    return "turkiye" if int(gorev_no[1:]) >= 25 else "genel"


def oku():
    """{(model, gorev_no): {"tr": {metrik: değer}, "en": {...}}}"""
    veri = defaultdict(dict)
    with open(GIRDI, encoding="utf-8-sig", newline="") as f:
        for s in csv.DictReader(f):
            if any(s[m] == "" for m in METRIKLER):
                print(f"UYARI: {s['dosya_adi']} ölçülememiş, karşılaştırmaya alınmadı.")
                continue
            veri[(s["model"], s["gorev_no"])][s["dil"]] = {m: float(s[m]) for m in METRIKLER}
    return {k: v for k, v in veri.items() if "tr" in v and "en" in v}


def satir_uret(grup, ciftler, metrik):
    tr = [c["tr"][metrik] for c in ciftler]
    en = [c["en"][metrik] for c in ciftler]
    fark = [a - b for a, b in zip(tr, en)]
    if any(fark):
        p = round(wilcoxon(tr, en, zero_method="wilcox").pvalue, 3)
    else:
        p = "NA"
    return {
        "grup": grup, "metrik": metrik, "n": len(ciftler),
        "ort_TR": round(statistics.mean(tr), 2), "ort_EN": round(statistics.mean(en), 2),
        "med_TR": round(statistics.median(tr), 2), "med_EN": round(statistics.median(en), 2),
        "TR>EN": sum(x > 0 for x in fark), "TR<EN": sum(x < 0 for x in fark),
        "esit": sum(x == 0 for x in fark), "wilcoxon_p": p,
    }


def main():
    veri = oku()
    modeller = sorted({m for m, _ in veri})
    gruplar = []
    for m in modeller:
        gruplar.append((m, [v for (mm, _), v in veri.items() if mm == m]))
    gruplar.append(("TUMU", list(veri.values())))
    for kat in ("genel", "turkiye"):
        gruplar.append((f"TUMU-{kat}", [v for (_, g), v in veri.items() if kategori(g) == kat]))
        for m in modeller:
            gruplar.append((f"{m}-{kat}",
                            [v for (mm, g), v in veri.items() if mm == m and kategori(g) == kat]))

    satirlar = [satir_uret(ad, ciftler, met) for ad, ciftler in gruplar for met in METRIKLER]
    with open(CIKTI, "w", encoding="utf-8-sig", newline="") as f:
        yazici = csv.DictWriter(f, fieldnames=list(satirlar[0].keys()))
        yazici.writeheader()
        yazici.writerows(satirlar)
    print(f"{len(veri)} TR-EN çifti karşılaştırıldı. Çıktı: {CIKTI}")


if __name__ == "__main__":
    main()
