"""AS4 dil analizi: üretilen kodlardaki tanımlayıcıların, yorumların ve hata mesajlarının dili.

Kullanım (proje ana klasöründen):
  python betikler/dil_analizi.py

Çıktılar:
  sonuclar/dil_analizi.csv       -> dosya başına sayımlar ve etiketler
  sonuclar/dil_analizi_ozet.csv  -> model x istem dili x görev grubu özeti

Yöntem (makalede 3. bölümde anlatılacak):
  * Tanımlayıcı: modelin kendi seçtiği adlar (değişken, parametre, iç fonksiyon, sınıf).
    İstemde verilen fonksiyon adı ve imzadaki parametre adları sayılmaz, çünkü model bunları seçmedi.
  * Her tanımlayıcı alt çizgi ve camelCase sınırlarından parçalara bölünür. Parçalar aşağıdaki
    elle hazırlanmış sözlükle Türkçe (TR), İngilizce (EN) veya nötr (i, n, x gibi tek harfler,
    iban gibi dilden bağımsız kısaltmalar) olarak etiketlenir. Türkçe karakter (ç, ğ, ı, ö, ş, ü)
    içeren parça doğrudan TR sayılır. Tanımlayıcı etiketi: yalnızca TR parça -> TR, yalnızca EN -> EN,
    ikisi birden -> karışık, hiçbiri -> nötr.
  * Yorum satırları, docstring'ler ve raise ile fırlatılan hata mesajları cümle olarak ele alınır:
    Türkçe karakter ya da Türkçe işlev sözcüğü/sözlük kelimesi TR puanı, İngilizce işlev sözcüğü/sözlük
    kelimesi EN puanı verir. Hangisi yüksekse o dil; eşitse belirsiz (örneğin yalnızca formül içeren yorum).
  * Tırnak içindeki örnek değerler dil kanıtı sayılmaz; yalnızca formül ya da kod içeren yorumlar belirsiz kalır.
  * Sözlükte olmayan parçalar ekrana yazdırılır; sözlüğe eklenmeden etiketlenmez (nötr sayılır).
"""
import ast
import csv
import io
import json
import re
import tokenize
from collections import defaultdict
from pathlib import Path

ANA = Path(__file__).resolve().parent.parent
URETILEN = ANA / "uretilen_kodlar"
GOREVLER = ANA / "gorevler"
CIKTI = ANA / "sonuclar" / "dil_analizi.csv"
OZET = ANA / "sonuclar" / "dil_analizi_ozet.csv"

TR_KARAKTER = re.compile("[çğıöşüÇĞİÖŞÜ]")

# Tanımlayıcı parçaları (küçük harfe çevrilmiş). Türkçe kelimeler modellerin yazdığı gibi
# ASCII karşılıklarıyla da yer alır (sonuc, rakamlar, unluler ...).
TR_PARCA = set("""
acilanlar agirlik alan alfabe alfabesi anahtar aradaki ayirici bas basamagi basamak baslangic
baslangiclar beklenen bicim bin binler binlik bir birinci birler carpan cep cevir ceviri cift ciftler
deger degismis deseni dizili dondurulmus donusum donusumler duzenli ek eleman eslesme gecici girdi
govde hane hanesi harf hatali hece heceler ince indeks indeksi indeksleri istisna istisnalar izinli
kalan kalin karakter kelime kelimeler kesim kesimler kesme kisim kontrol konumlari kurus medyan metin
mevcut miktar milyon milyonlar on onceki ondalik ondalikli onlar onuncu ornekler orta ortalama ozel
parcalar rakam rakamlar resmi sabit satir sayi sayilari sayisal sayisi sesli sesliler sinir sinirlar
sira sirali sirasi son sonraki sonu sonuc standart tablo tablosu tam tatiller tek tekler temiz testler
tipler toplam toplami turk turkce uc ulusal uluslararasi unlu unluler unsuz uzunluk yazi yeniden yer
yigin yuz yuzler
""".split())

EN_PARCA = set("""
account alphabet args at bad bank best bit ch char chars check clean cleaned code common cons coord
count counts curr current cut digit digits distance distinct element eleventh end even filtered first
flag frequency group has hashable high idx is item items largest last left len1 len2 length letters
low mapping matching max mid middle most name normalized num number numbers numeric nums odd onset
openers openings order ordered pair pairs parts plus point pos positions prefix prev prev1 prev2 prime
ranked rearranged reserved result right second seen shift shortest sieve sorted split stack start
starts step str subscriber sum temp tenth text tmp total turkish unhashable unique val value vowel
vowels word words indices merged
""".split())

NOTR_PARCA = set("a b c d i j k n o p r s v w x v1 v2 dx dy iban ascii tr limit".split())

# Cümle (yorum, docstring, hata mesajı) sınıflandırması için işlev sözcükleri ve sık kelimeler.
TR_KELIME = TR_PARCA | set("""
ve veya ile icin için bu bir olmali olmalı olmalidir olmalıdır degil değil ise olarak olamaz liste
listesi listeye eleman elemanlar var yok en az bos boş gibi alt bekleniyordu verildi bulundu indekste
kalburu boyut kontrolleri arasinda arasında eksik ekle heceyi
""".split())

EN_KELIME = EN_PARCA | set("""
the an are be must of to and or not if in by for with as so it its that this all each only input
list string integer integers expected got remove move convert return returns characters character
cannot should every new never always without into from than then when which whose there their
lowercase uppercase format valid check type types empty non negative positive syllable syllables
vowel consonant consonants mobile country leading national international between rotation sort
descending ascending exactly least one two any accept explicitly excluded subclass exclude booleans
shape checks validate exclusive palatal
""".split())


def gorev_bilgileri():
    bilgi = {}
    for yol in GOREVLER.glob("G*.json"):
        d = json.loads(yol.read_text(encoding="utf-8"))
        imza = ast.parse(d["fonksiyon_imzasi"].strip().rstrip(":") + ":\n    pass")
        verilen = {d["fonksiyon_adi"]}
        for dugum in ast.walk(imza):
            if isinstance(dugum, ast.arg):
                verilen.add(dugum.arg)
        bilgi[d["gorev_no"]] = verilen
    return bilgi


def parcala(ad):
    return [p.lower() for p in re.split(r"_+|(?<=[a-z0-9])(?=[A-Z])", ad) if p]


def tanimlayici_etiketi(ad, bilinmeyen):
    tr = en = False
    for p in parcala(ad):
        if TR_KARAKTER.search(p) or p in TR_PARCA:
            tr = True
        elif p in EN_PARCA:
            en = True
        elif p not in NOTR_PARCA and not p.isdigit():
            bilinmeyen.add(p)
    if tr and en:
        return "karisik"
    return "TR" if tr else "EN" if en else "notr"


def cumle_etiketi(metin):
    if TR_KARAKTER.search(metin):
        return "TR"
    # Tırnak içindeki örnek değerler ('ortalama', "ek-stra" gibi) dil kanıtı sayılmaz.
    metin = re.sub(r"'[^'\n]*'|\"[^\"\n]*\"", " ", metin)
    kelimeler = re.findall(r"[A-Za-z]+", metin.lower())
    tr = sum(k in TR_KELIME for k in kelimeler)
    en = sum(k in EN_KELIME for k in kelimeler)
    if tr > en:
        return "TR"
    if en > tr:
        return "EN"
    return "belirsiz"


def dosya_dili(etiketler):
    """TR/EN etiketlerinin listesinden dosya düzeyinde tek etiket."""
    tr = etiketler.count("TR")
    en = etiketler.count("EN")
    if tr and en:
        return "karisik"
    if tr:
        return "Turkce"
    if en:
        return "Ingilizce"
    return "yok" if not etiketler else "belirsiz"


def mesaj_metni(dugum):
    if isinstance(dugum, ast.Constant) and isinstance(dugum.value, str):
        return dugum.value
    if isinstance(dugum, ast.JoinedStr):
        return " ".join(mesaj_metni(v) if not isinstance(v, ast.FormattedValue) else "{}" for v in dugum.values)
    if isinstance(dugum, ast.BinOp):
        return mesaj_metni(dugum.left) + " " + mesaj_metni(dugum.right)
    return ""


def analiz_et(yol, verilen, bilinmeyen):
    kaynak = yol.read_text(encoding="utf-8")
    agac = ast.parse(kaynak)

    adlar = set()
    for d in ast.walk(agac):
        if isinstance(d, ast.Name) and isinstance(d.ctx, ast.Store):
            adlar.add(d.id)
        elif isinstance(d, ast.arg):
            adlar.add(d.arg)
        elif isinstance(d, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            adlar.add(d.name)
    adlar -= verilen
    t_etiket = [tanimlayici_etiketi(a, bilinmeyen) for a in sorted(adlar)]

    yorumlar = []
    for tk in tokenize.generate_tokens(io.StringIO(kaynak).readline):
        if tk.type == tokenize.COMMENT:
            yorumlar.append(tk.string.lstrip("#").strip())
    for d in ast.walk(agac):
        if isinstance(d, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            doc = ast.get_docstring(d)
            if doc:
                yorumlar.append(doc)
    y_etiket = [cumle_etiketi(y) for y in yorumlar if y]

    mesajlar = []
    for d in ast.walk(agac):
        if isinstance(d, ast.Raise) and isinstance(d.exc, ast.Call) and d.exc.args:
            m = mesaj_metni(d.exc.args[0]).strip()
            if m:
                mesajlar.append(m)
    m_etiket = [cumle_etiketi(m) for m in mesajlar]

    ascii_disi_ad = sum(not a.isascii() for a in adlar)
    tr_karakterli_string = any(
        isinstance(d, ast.Constant) and isinstance(d.value, str) and TR_KARAKTER.search(d.value)
        for d in ast.walk(agac)
    )
    return {
        "tanimlayici_sayisi": len(t_etiket),
        "tr_tanimlayici": t_etiket.count("TR"),
        "en_tanimlayici": t_etiket.count("EN"),
        "karisik_tanimlayici": t_etiket.count("karisik"),
        "notr_tanimlayici": t_etiket.count("notr"),
        "tanimlayici_dili": dosya_dili([e if e != "karisik" else "TR" for e in t_etiket] +
                                       (["EN"] if "karisik" in t_etiket else [])) if t_etiket else "yok",
        "yorum_sayisi": len(y_etiket),
        "tr_yorum": y_etiket.count("TR"),
        "en_yorum": y_etiket.count("EN"),
        "yorum_dili": dosya_dili(y_etiket),
        "hata_mesaji_sayisi": len(m_etiket),
        "tr_hata_mesaji": m_etiket.count("TR"),
        "en_hata_mesaji": m_etiket.count("EN"),
        "hata_mesaji_dili": dosya_dili(m_etiket),
        "ascii_disi_tanimlayici": ascii_disi_ad,
        "tr_karakterli_string": tr_karakterli_string,
    }


def main():
    verilen = gorev_bilgileri()
    bilinmeyen = set()
    satirlar = []
    for yol in sorted(URETILEN.glob("*_G*_*.py")):
        model, gorev, dil = yol.stem.rsplit("_", 2)
        if dil not in ("tr", "en"):
            continue
        grup = "turkiye" if int(gorev[1:]) >= 25 else "genel"
        s = {"dosya": yol.name, "model": model, "gorev_no": gorev, "dil": dil, "gorev_grubu": grup}
        s.update(analiz_et(yol, verilen[gorev], bilinmeyen))
        satirlar.append(s)

    CIKTI.parent.mkdir(exist_ok=True)
    with open(CIKTI, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(satirlar[0]))
        w.writeheader()
        w.writerows(satirlar)

    gruplar = defaultdict(list)
    for s in satirlar:
        gruplar[(s["model"], s["dil"], s["gorev_grubu"])].append(s)
        gruplar[(s["model"], s["dil"], "tumu")].append(s)
        gruplar[("tumu", s["dil"], s["gorev_grubu"])].append(s)
        gruplar[("tumu", s["dil"], "tumu")].append(s)
    ozet = []
    for (model, dil, grup), ss in sorted(gruplar.items()):
        dilli = sum(s["tr_tanimlayici"] + s["en_tanimlayici"] + s["karisik_tanimlayici"] for s in ss)
        o = {
            "model": model, "dil": dil, "gorev_grubu": grup, "dosya_sayisi": len(ss),
            "tanimlayici_toplam": sum(s["tanimlayici_sayisi"] for s in ss),
            "tr_tanimlayici_orani": round(sum(s["tr_tanimlayici"] for s in ss) / dilli, 3) if dilli else "",
            "en_tanimlayici_orani": round(sum(s["en_tanimlayici"] for s in ss) / dilli, 3) if dilli else "",
            "karisik_tanimlayici_orani": round(sum(s["karisik_tanimlayici"] for s in ss) / dilli, 3) if dilli else "",
        }
        for alan in ("tanimlayici_dili", "yorum_dili", "hata_mesaji_dili"):
            for deger in ("Turkce", "Ingilizce", "karisik", "belirsiz", "yok"):
                o[f"{alan}_{deger}"] = sum(s[alan] == deger for s in ss)
        o["ascii_disi_tanimlayici_dosya"] = sum(s["ascii_disi_tanimlayici"] > 0 for s in ss)
        ozet.append(o)
    with open(OZET, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(ozet[0]))
        w.writeheader()
        w.writerows(ozet)

    print(f"{len(satirlar)} dosya analiz edildi -> {CIKTI.relative_to(ANA)}, {OZET.relative_to(ANA)}")
    if bilinmeyen:
        print("Sözlükte olmayan tanımlayıcı parçaları (nötr sayıldı, sözlüğe eklenmeli):", " ".join(sorted(bilinmeyen)))


if __name__ == "__main__":
    main()
