"""Görev istemlerinin çeviri kurallarına (CEVIRI_KURALLARI.md) uyup uymadığını kontrol eder.

Kullanım (proje ana klasöründen):
  python betikler/istem_kontrol.py            -> tüm görevleri kontrol eder
  python betikler/istem_kontrol.py G01 G25    -> yalnızca verilen görevleri kontrol eder

HATA  : kural ihlali, düzeltilmeden görev "bitti" sayılmaz.
UYARI : bir insanın bakması gereken durum (yanlış alarm olabilir).
"""
import json
import re
import sys
from pathlib import Path

ANA_KLASOR = Path(__file__).resolve().parent.parent
GOREVLER = ANA_KLASOR / "gorevler"

ACILIS = {
    "en": "Write a Python function with the following signature:",
    "tr": "Aşağıdaki imzaya sahip bir Python fonksiyonu yaz:",
}
KAPANIS = {
    "en": "Use exactly the function name and signature given above.",
    "tr": "Yukarıda verilen fonksiyon adını ve imzayı aynen kullan.",
}

# Sözlükte seçilen terim yerine kullanılmaması gereken karşılıklar (Bölüm 3)
YASAK_TERIMLER = {
    r"\bdize\w*": "string",
    r"\bkarakter dizi\w*": "string",
    r"(?<!karakter )\bdizi\w*": "liste",
    r"\bsözcü\w*": "kelime",
    r"\bgeri döndür\w*": "döndür",
    r"\bhata ver\w*": "... fırlat",
    r"\bhata yükselt\w*": "... fırlat",
    r"\bboolean\b": "True/False",
}

ZORUNLU_ALANLAR = ["gorev_no", "kategori", "zorluk", "fonksiyon_adi", "fonksiyon_imzasi",
                   "istem_en", "istem_tr", "test_dosyasi", "referans_dosyasi"]


def kod_ogeleri(metin, imza):
    """Metinde iki dilde de aynen geçmesi gereken öğeleri çıkarır (Bölüm 2)."""
    metin = metin.replace(imza, "")
    tirnakli = re.findall(r'"[^"]*"', metin)
    metin = re.sub(r'"[^"]*"', " ", metin)
    sayilar = re.findall(r"(?<![\w.])\d+(?:\.\d+)?(?!\w|\.\d)", metin)
    kod = re.findall(r"\b(?:True|False|None|[A-Z][A-Za-z]*Error|[a-z_]+\.[a-z_]+)\b", metin)
    return sorted(tirnakli + sayilar + kod)


def gorevi_kontrol_et(gorev):
    hatalar, uyarilar = [], []
    eksik = [a for a in ZORUNLU_ALANLAR if a not in gorev]
    if eksik:
        return [f"eksik alan: {', '.join(eksik)}"], []

    imza = gorev["fonksiyon_imzasi"]
    if f"def {gorev['fonksiyon_adi']}(" not in imza:
        hatalar.append("fonksiyon_adi ile fonksiyon_imzasi uyuşmuyor")
    if re.search(r"[çğıöşüÇĞİÖŞÜ]", imza):
        hatalar.append("fonksiyon imzasında Türkçe karakter var")

    for dil in ("en", "tr"):
        istem = gorev[f"istem_{dil}"].strip()
        if not istem.startswith(ACILIS[dil]):
            hatalar.append(f"istem_{dil} standart giriş cümlesiyle başlamıyor")
        if not istem.endswith(KAPANIS[dil]):
            hatalar.append(f"istem_{dil} standart kapanış cümlesiyle bitmiyor")
        if istem.count(imza) != 1:
            hatalar.append(f"istem_{dil} içinde imza tam olarak bir kez geçmiyor")

    en_kod = kod_ogeleri(gorev["istem_en"], imza)
    tr_kod = kod_ogeleri(gorev["istem_tr"], imza)
    if en_kod != tr_kod:
        sadece_en = sorted(set(en_kod) - set(tr_kod))
        sadece_tr = sorted(set(tr_kod) - set(en_kod))
        ayrinti = []
        if sadece_en:
            ayrinti.append(f"yalnızca EN'de: {sadece_en}")
        if sadece_tr:
            ayrinti.append(f"yalnızca TR'de: {sadece_tr}")
        hatalar.append("kod öğeleri / örnek değerler iki istemde aynı değil (" + "; ".join(ayrinti or ["tekrar sayısı farklı"]) + ")")

    tr_kucuk = gorev["istem_tr"].lower()
    for kalip, onerilen in YASAK_TERIMLER.items():
        bulunan = re.search(kalip, tr_kucuk)
        if bulunan:
            uyarilar.append(f"istem_tr'de '{bulunan.group()}' geçiyor, sözlükteki karşılık: '{onerilen}'")

    oran = len(gorev["istem_tr"]) / max(len(gorev["istem_en"]), 1)
    if not 0.8 <= oran <= 1.35:
        uyarilar.append(f"TR/EN uzunluk oranı {oran:.2f}, bir istemde fazladan bilgi olabilir")

    return hatalar, uyarilar


def main(secilenler):
    dosyalar = sorted(GOREVLER.glob("G*.json"))
    if secilenler:
        dosyalar = [d for d in dosyalar if d.stem in secilenler]
    toplam_hata = 0
    for yol in dosyalar:
        try:
            gorev = json.loads(yol.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            print(f"{yol.stem}: HATA  JSON okunamadı: {e}")
            toplam_hata += 1
            continue
        hatalar, uyarilar = gorevi_kontrol_et(gorev)
        if not hatalar and not uyarilar:
            print(f"{yol.stem}: tamam")
        for h in hatalar:
            print(f"{yol.stem}: HATA  {h}")
        for u in uyarilar:
            print(f"{yol.stem}: UYARI {u}")
        toplam_hata += len(hatalar)
    print(f"\n{len(dosyalar)} görev kontrol edildi, {toplam_hata} hata.")
    return 1 if toplam_hata else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
