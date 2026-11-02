"""
Kod Kalitesi Ölçüm Betiği
- Pylint Skoru (0–10): Kod stili ve PEP 8 uyumu
- Siklomatik Karmaşıklık (Radon CC): Mantıksal karmaşıklık (Sayısal değer ve A–F notu)
- Mantıksal Satır Sayısı (Radon Raw - SLOC): Kod uzunluğu ve yoğunluğu
"""

import csv
from io import StringIO
import os
from pylint.lint import Run
from pylint.reporters.text import TextReporter
from radon.complexity import cc_rank, cc_visit
from radon.raw import analyze


def satir_sayisi_hesapla(kod: str) -> dict:
    """Radon Raw analizi ile toplam ve mantıksal satır sayısını (SLOC) çıkarır."""
    try:
        ham = analyze(kod)
        return {"loc": ham.loc, "sloc": ham.sloc, "yorum": ham.comments}
    except Exception:
        satirlar = kod.splitlines()
        dolu = [s for s in satirlar if s.strip() and not s.strip().startswith("#")]
        return {"loc": len(satirlar), "sloc": len(dolu), "yorum": 0}


def karmasiklik_hesapla(kod: str) -> dict:
    """Radon CC ile döngüsel karmaşıklık puanını ve A-F harf derecesini hesaplar."""
    try:
        bloklar = cc_visit(kod)
        if not bloklar:
            return {"ortalama_cc": 1.0, "maks_cc": 1, "derece": "A"}
        skorlar = [b.complexity for b in bloklar]
        ort = round(sum(skorlar) / len(skorlar), 2)
        maks = max(skorlar)
        derece = cc_rank(maks)
        return {
            "ortalama_cc": ort,
            "maks_cc": maks,
            "derece": derece
        }
    except Exception:
        return {"ortalama_cc": 0.0, "maks_cc": 0, "derece": "N/A"}


def pylint_puani_al(dosya_yolu: str) -> float:
    """Pylint çalıştırarak 0-10 arası genel kalite puanı döndürür."""
    pylint_ciktisi = StringIO()
    raporcu = TextReporter(pylint_ciktisi)
    try:
        kosucu = Run(
            [dosya_yolu, "--disable=C0114,C0115,C0116", "--score=y"],
            reporter=raporcu,
            exit=False
        )
        puan = kosucu.linter.stats.global_note
        return max(0.0, round(puan, 2))
    except Exception:
        return 0.0


def tumunu_olc(kok_dizin="uretilen_kodlar"):
    sonuclar = []
    baslik = f"{'Dosya':<35} | {'Pylint':<8} | {'Ort CC':<8} | {'Not':<5} | {'SLOC':<6} | {'LOC':<6}"
    print(baslik)
    print("-" * len(baslik))

    for kok, _, dosyalar in os.walk(kok_dizin):
        for dosya in sorted(dosyalar):
            if not dosya.endswith(".py"):
                continue

            tam_yol = os.path.join(kok, dosya)
            with open(tam_yol, "r", encoding="utf-8") as f:
                kod = f.read()

            satir_bilgi = satir_sayisi_hesapla(kod)
            cc_bilgi = karmasiklik_hesapla(kod)
            pylint_skor = pylint_puani_al(tam_yol)

            goreli_yol = os.path.relpath(tam_yol, kok_dizin)
            print(f"{goreli_yol:<35} | {pylint_skor:<8} | {cc_bilgi['ortalama_cc']:<8} | {cc_bilgi['derece']:<5} | {satir_bilgi['sloc']:<6} | {satir_bilgi['loc']:<6}")

            sonuclar.append({
                "dosya": goreli_yol,
                "pylint_puani": pylint_skor,
                "ortalama_karmasiklik": cc_bilgi["ortalama_cc"],
                "maks_karmasiklik": cc_bilgi["maks_cc"],
                "karmasiklik_derecesi": cc_bilgi["derece"],
                "mantiksal_satir_sloc": satir_bilgi["sloc"],
                "toplam_satir_loc": satir_bilgi["loc"],
            })

    if sonuclar:
        csv_yolu = "kalite_sonuclari.csv"
        with open(csv_yolu, "w", newline="", encoding="utf-8") as f:
            yazici = csv.DictWriter(f, fieldnames=sonuclar[0].keys())
            yazici.writeheader()
            yazici.writerows(sonuclar)
        print(f"\nAnaliz tamamlandı. Sonuçlar '{csv_yolu}' dosyasına aktarıldı.")
    else:
        print("\n'uretilen_kodlar' klasöründe henüz analiz edilecek kod bulunamadı.")


if __name__ == "__main__":
    tumunu_olc()