# İstem Verme Kuralları

> **Durum:** Taslak, ekip onayı bekliyor (hazırlayan: Nisa, 27 Ekim 2026)
> Deneyi yapan herkes 72 istemin tamamında bu kurallara uyar.

## 1. Sohbet
- Her istem için **yeni bir sohbet** açılır.
- Aynı görevin Türkçe ve İngilizce istemi **ayrı sohbetlerde** sorulur.

## 2. İstem
- İstem `gorevler/GXX.json` dosyasından (`istem_tr` / `istem_en`) **olduğu gibi** kopyalanır.
- Önüne veya arkasına hiçbir şey eklenmez, içinde değişiklik yapılmaz.

## 3. Hesap ve ayarlar
- Bir modelin 72 isteminin hepsi **aynı hesap türüyle** (ücretsiz veya ücretli) sorulur.
- **Hafıza (memory) ve özel talimatlar kapalı** olur. Varsa geçici/gizli sohbet modu kullanılır.
- ❓ *Toplantıda karar verilecek:* Ücretsiz mi, ücretli hesap mı kullanılacak?

## 4. Cevaptan kodun alınması
- Cevaptaki **ilk Python kod kutusu** alınır.
- Kod birden fazla kutuya bölünmüşse, istenen fonksiyonu içeren kutu alınır.
- Hiç kod kutusu yoksa cevabın tamamı kaydedilir.
- Alınan kod **hiçbir şekilde düzeltilmez.**

## 5. Tekrar deneme
- Kod yanlış veya hatalı olsa bile **yeniden sorulmaz.**
- Yalnızca teknik bir sorun olursa (cevap yarıda kesildi, site hata verdi) aynı istem yeni bir sohbette **bir kez** daha sorulur ve bu durum not edilir.

## 6. Kayıt
- Dosya adı: `model_gorevno_dil.py` (ör. `model2_G01_tr.py`), klasör: `uretilen_kodlar/`.
- Her modelin sorumlusu ortak tabloya şunları yazar: **model adı ve sürümü** (arayüzde göründüğü gibi), **hesap türü**, **tarih**, varsa **notlar** (ör. tekrar sorulan istemler).
- ❓ *Toplantıda karar verilecek:* Ortak tablo nerede tutulacak?

## 7. Sıra
- **Tek numaralı** görevlerde (G01, G03, …) önce Türkçe, sonra İngilizce sorulur.
- **Çift numaralı** görevlerde (G02, G04, …) önce İngilizce, sonra Türkçe sorulur.
