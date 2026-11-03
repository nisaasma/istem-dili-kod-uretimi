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
- **Sistem mesajı yok:** Hafıza (memory) ve özel talimatlar (custom instructions) **kapalı** olur. Varsa geçici/gizli sohbet modu kullanılır.
- **Sıcaklık (temperature):** Ayarlanabiliyorsa her modelde aynı değer kullanılır. Web arayüzünde ayarlanamıyorsa varsayılan değerde bırakılır ve bu durum `modeller.csv` dosyasına not edilir (makalede geçerlilik tehdidi olarak belirtilir).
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
- Her modelin sorumlusu `uretilen_kodlar/modeller.csv` dosyasındaki kendi satırına şunları yazar: **model adı ve sürümü** (arayüzde göründüğü gibi), **hesap türü**, **üretim tarihi**, varsa **notlar** (ör. tekrar sorulan istemler, sıcaklık ayarlanamadı).
- Test betiği (`betikler/calistir.py`) bu bilgileri otomatik olarak `sonuclar/sonuclar.csv` tablosuna ekler.

## 7. Sıra
- **Tek numaralı** görevlerde (G01, G03, …) önce Türkçe, sonra İngilizce sorulur.
- **Çift numaralı** görevlerde (G02, G04, …) önce İngilizce, sonra Türkçe sorulur.

## İlgili belgeler
- İstemlerin nasıl yazılıp çevrileceği: `CEVIRI_KURALLARI.md` (İrem)
- İstem biçimi kontrolü: `python betikler/istem_kontrol.py`
- Testlerin çalıştırılması: `python betikler/calistir.py`
