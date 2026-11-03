import os
import ast
import csv
import re
from pathlib import Path
from pylint.lint import Run
from pylint.reporters.text import TextReporter
import io
from radon.complexity import cc_visit
from radon.raw import analyze

def analiz_et(dosya_yolu):
    sonuc = {
        "pylint_puani": "",
        "ortalama_cc": "",
        "maks_cc": "",
        "sloc": "",
        "yorum_satiri": ""
    }
    
    try:
        with open(dosya_yolu, "r", encoding="utf-8") as f:
            kod = f.read()
    except Exception:
        return sonuc

    # Sözdizimi kontrolü
    try:
        ast.parse(kod)
    except SyntaxError:
        return sonuc

    # Radon Analizi (CC ve Raw Metrikler)
    try:
        cc_bloklar = cc_visit(kod)
        if cc_bloklar:
            karmaşıklıklar = [b.complexity for b in cc_bloklar]
            sonuc["ortalama_cc"] = round(sum(karmaşıklıklar) / len(karmaşıklıklar), 2)
            sonuc["maks_cc"] = max(karmaşıklıklar)
        else:
            sonuc["ortalama_cc"] = 1.0
            sonuc["maks_cc"] = 1

        raw = analyze(kod)
        sonuc["sloc"] = raw.sloc
        sonuc["yorum_satiri"] = raw.comments
    except Exception:
        pass

    # Pylint Analizi
    try:
        pylint_ciktisi = io.StringIO()
        reporter = TextReporter(pylint_ciktisi)
        # Güvenlik ve performans için standart kurallarla koş
        Run([dosya_yolu, "--score=y", "--disable=all", "--enable=E,W,C,R"], reporter=reporter, exit=False)
        cikti_metni = pylint_ciktisi.getvalue()
        
        eslesme = re.search(r"Your code has been rated at ([-0-9.]+)/10", cikti_metni)
        if eslesme:
            sonuc["pylint_puani"] = round(float(eslesme.group(1)), 2)
    except Exception:
        pass

    return sonuc

def main():
    kok_dizin = Path(__file__).resolve().parent.parent
    kod_dizini = kok_dizin / "uretilen_kodlar"
    cikti_klasoru = kok_dizin / "sonuclar"
    cikti_klasoru.mkdir(parents=True, exist_ok=True)
    cikti_csv = cikti_klasoru / "kalite_sonuclari.csv"

    satirlar = []
    
    if kod_dizini.exists():
        for dosya in kod_dizini.glob("*.py"):
            ad = dosya.stem
            parcalar = ad.split("_")
            
            # Format: model_gorev_dil.py (örn: gpt4o_G01_tr.py)
            model = parcalar[0] if len(parcalar) > 0 else ""
            gorev_no = parcalar[1] if len(parcalar) > 1 else ""
            dil = parcalar[2] if len(parcalar) > 2 else ""

            olcumler = analiz_et(str(dosya))
            
            satir = {
                "dosya_adi": dosya.name,
                "model": model,
                "gorev_no": gorev_no,
                "dil": dil,
                **olcumler
            }
            satirlar.append(satir)

    alanlar = [
        "dosya_adi", "model", "gorev_no", "dil",
        "pylint_puani", "ortalama_cc", "maks_cc", "sloc", "yorum_satiri"
    ]

    with open(cikti_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=alanlar)
        writer.writeheader()
        if satirlar:
            writer.writerows(satirlar)

    print(f"Kalite ölçümü tamamlandı. Çıktı: {cikti_csv}")

if __name__ == "__main__":
    main()