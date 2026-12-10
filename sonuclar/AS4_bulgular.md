# AS4 bulguları: tanımlayıcı, yorum ve hata mesajı dili (İrem, 10.12.2026)

Veri: `sonuclar/dil_analizi.csv` (216 dosya) ve `sonuclar/dil_analizi_ozet.csv`.
Betik: `python3 betikler/dil_analizi.py` (yöntem açıklaması betiğin başında).
Üç model × 36 görev × 2 istem dili. Sayılar betiğin çıktısından alındı.

## Yöntem özeti (3. bölüm için)
- Tanımlayıcı: modelin kendi seçtiği adlar (değişken, parametre, iç fonksiyon). İstemde verilen fonksiyon adı ve imzadaki parametre adları sayılmadı.
- Adlar `_` ve camelCase sınırlarından parçalara bölündü. Parçalar elle hazırlanmış bir sözlükle Türkçe / İngilizce / nötr olarak etiketlendi; nötr parçalar `i`, `n`, `x`, `iban` gibi dilden bağımsız adlar. Sözlük betiğin içinde duruyor; sözlükte olmayan parça kalmadı.
- Yorum satırları, docstring'ler ve `raise` mesajları cümle düzeyinde etiketlendi. Türkçe karakter ya da Türkçe/İngilizce işlev sözcüklerinden hangisi baskınsa o dil seçildi. Yalnızca formül veya örnek değer içeren yorumlar "belirsiz" sayıldı.
- Sınıflandırma kuralı belirsiz ve Türkçe sınıflanan tüm ASCII yorumlar/mesajlar elle kontrol edildi. Ayrıca 14 dosyalık rastgele bir örneklemde etiketler dosyalarla karşılaştırıldı; uyumsuzluk bulunmadı.

## Bulgular
1. **Tanımlayıcı dili istemin dilini değil, verilen imzanın dilini izliyor.**
   - İmzası İngilizce olan genel görevlerde (G01–G24, G22 ve G24 hariç) TR istemlerle üretilen kodlardaki dil taşıyan tanımlayıcıların yalnızca %2,7'si Türkçe (149'un 4'ü; 4'ü de Claude'dan). EN istemlerde bu oran %0.
   - İmzası Türkçe olan G22 (`matris_dondur`) ve G24 (`liste_ozeti`) görevlerinde tanımlayıcıların tamamı Türkçe; bu her iki istem dilinde de böyle (TR istem 17/17, EN istem 13/13).
   - Türkiye'ye özgü görevlerde (G25–G36, imzalar Türkçe) Türkçe tanımlayıcı oranı TR istemlerde %92,8, EN istemlerde %66,9. Modele göre TR/EN: ChatGPT %94,3/%90,0, Claude %97,9/%84,6, Gemini %87,5/%39,7. İstem dilinin etkisi en çok Gemini'de görülüyor.
2. **Yorumlar ve hata mesajları istemin dilini izliyor.**
   - TR istemlerde yorum içeren 55 dosyanın 53'ünde yorumlar Türkçe. EN istemlerde yorum içeren 56 dosyanın 46'sı İngilizce, 7'si Türkçe (hepsi Türkçe imzalı görevlerde), 3'ü karışık.
   - Modeller yorum yazma sıklığında çok farklı. TR istemlerde yorum içeren dosya sayısı: Claude 35/36, Gemini 16/36, ChatGPT 4/36.
   - TR istemlerde hata mesajı olan dosyaların 68'inde mesaj Türkçe, 10'unda İngilizce (ChatGPT 3, Gemini 7, Claude 0).
3. **Dil karışımı yaygın.** TR istemle üretilen 108 dosyanın 48'inde tanımlayıcılar İngilizce, yorumlar ve/veya hata mesajları Türkçe (ChatGPT 16, Claude 17, Gemini 15). EN istemlerde bu desen hiç yok (0/108).
4. **Türkçe karakter kullanımı.**
   - 216 dosyanın hiçbirinde ASCII dışı (ç, ğ, ı, ö, ş, ü içeren) tanımlayıcı yok. Türkçe adlar her zaman ASCII'ye çevrilerek yazılmış (`sonuc`, `unluler`, `basamagi`).
   - Türkçe karakterler yalnızca string ve yorumlarda geçiyor. Türkçe karakterli string içeren dosya sayısı TR istemlerde 86/108, EN istemlerde 23/108.
5. **Türkçe karakterler hataya yol açıyor mu? (ön test çalıştırması, aşağıdaki nota bakın)**
   - Hiçbir dosyada sözdizimi, kodlama (encoding) ya da import hatası yok.
   - Doğrudan karakter işleme isteyen görevler (G29 ₺ biçimi, G31 Türkçe büyük harf, G32 Türk alfabesiyle sıralama, G36 ASCII'ye çevirme) üç modelde, iki istem dilinde de testlerin tamamını geçti (24/24).
   - Türkiye görevlerindeki hatalar karakterlerden değil, kural bilgisinden kaynaklanıyor: G34'te TDK istisnaları (saat, harf, kalp, gol; ChatGPT ve Gemini, iki dilde de), G27'de VKN algoritması (ChatGPT TR), G35'te üç ünsüz kuralı (Gemini EN).

## Notlar ve sınırlılıklar
- **Testler:** 5. maddedeki test sonuçları benim `calistir.py` içindeki test fonksiyonunu CSV'ye yazmadan çalıştırmamdan geldi. Resmi sonuç Nisa'nın üreteceği `sonuclar/sonuclar.csv` olacak; sayıları oradan teyit edin.
- **Karıştırıcı etken:** İmza dili ile görev grubu iç içe; Türkiye görevlerinin hepsinde imza Türkçe. Bu yüzden "TR istem Türkçe ad üretiyor" sonucu imzadan ayrılamaz. G22 ve G24 bu etkiyi genel görevlerde de gösteriyor.
- **Etiketleme sözlüğü:** Sözlük bu veri setindeki adlardan elle oluşturuldu. Yeni kod eklenirse betik sözlükte olmayan parçaları ekrana yazar; sözlüğün güncellenmesi gerekir.
- **ChatGPT örnekleme koşulu:** ChatGPT G30 EN yanıtında web araması yaptı (deney kaydında not var).
