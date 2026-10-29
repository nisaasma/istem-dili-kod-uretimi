# Çeviri Kuralları

Tek bir amacımız var: Türkçe ve İngilizce istem **aynı bilgiyi** vermeli, aradaki tek fark dil olmalı.
Bir istemde fazladan bir ipucu, örnek ya da açıklama varsa ölçtüğümüz şey dil etkisi olmaktan çıkar.

Kontrol: `python3 betikler/istem_kontrol.py` (aşağıdaki kuralların otomatik kontrol edilebilenlerine bakar).

## 1. İş akışı

1. **İngilizce istem kaynaktır.** Genel görevlerde önce İngilizce yazılır (veya hazır setten uyarlanır).
2. **Türkçe istem elle çevrilir.** Google Translate, DeepL veya bir dil modeli kullanılmaz. Makine çevirisi
   dil modellerinin "alışık olduğu" bir Türkçe üretebilir; bu da sonuçları Türkçe lehine çarpıtır.
3. **Betik çalıştırılır.** `HATA` varsa düzeltilir, `UYARI` varsa okunup karar verilir.
4. **Çapraz kontrol:** Kontrol eden kişi önce **yalnızca Türkçe istemi** okur, fonksiyonun ne yapması
   gerektiğini tek cümleyle yazar. Sonra İngilizce istemi okur. İki anlayış farklıysa istem düzeltilir.

## 2. Çevrilmeyenler

İki istemde de **karakteri karakterine aynı** kalır:

| Öğe | Örnek |
| --- | --- |
| Fonksiyon imzası ve adı | `def count_words(text: str) -> int:` |
| Python değerleri ve hata adları | `True`, `False`, `None`, `TypeError`, `ValueError` |
| Modül ve tür adları | `datetime.date`, `int`, `str` |
| Tırnak içindeki örnek değerler | `"+905321234567"`, `"merhaba dünya"` |
| Sayılar (kod biçiminde) | `0.5`, `1000`, `999999999` |

- **Sayılar kod biçiminde yazılır:** Türkçe istemde de ondalık ayırıcı nokta, binlik ayırıcı yok.
  (`0,5` veya `1.000` yazılmaz; model bunları yanlış okuyabilir.) Bu, Türkçe yazım kuralına aykırı
  bilinçli bir tercihtir; makalede geçerlilik tehditleri bölümünde belirtilir.
- **Örnek metinler çevrilmez.** İngilizce istemde `"hello world"` örneği varsa Türkçe istemde de
  `"hello world"` kalır. Örnek iki dilde farklı olursa model farklı veri görmüş olur.
- **Fonksiyon adlarında Türkçe karakter kullanılmaz** (`tc_kimlik_gecerli_mi`, `tç_kimlik` değil).
- **Türkçe istemde Türkçe karakterler eksiksiz kullanılır** (`donusturur` değil `dönüştürür`).

## 3. Terim sözlüğü

Aynı kavram her görevde aynı kelimeyle karşılanır. Sözlükte olmayan bir terim gerekirse önce
buraya eklenir, sonra kullanılır.

| İngilizce | Türkçe | Kullanılmayan |
| --- | --- | --- |
| function | fonksiyon | işlev |
| string | string | dize, karakter dizisi |
| list | liste | dizi |
| dictionary | sözlük | dict |
| set | küme | |
| tuple | tuple | demet |
| integer | tam sayı | |
| float / decimal number | ondalıklı sayı | |
| parameter / argument | parametre / argüman | |
| input / output | girdi / çıktı | |
| return | döndür | geri döndür |
| raise (an error) | ... fırlat | hata ver, yükselt |
| character / letter / digit | karakter / harf / rakam | |
| word | kelime | sözcük |
| element / index | eleman / indeks | öğe |
| key / value | anahtar / değer | |
| empty | boş | |
| whitespace | boşluk karakteri | |
| leading / trailing | baştaki / sondaki | |
| ascending / descending | artan / azalan | |
| inclusive | sınırlar dahil | |
| non-negative | sıfır veya pozitif | negatif olmayan |
| case-insensitive | büyük-küçük harf duyarsız | |
| duplicate | tekrar eden | kopya |
| You may assume ... | ... varsayabilirsin | |

## 4. Kalıp cümleler

Her istem aynı giriş ve kapanışla yazılır; betik bunları kontrol eder.

| | İngilizce | Türkçe |
| --- | --- | --- |
| Giriş | Write a Python function with the following signature: | Aşağıdaki imzaya sahip bir Python fonksiyonu yaz: |
| Kapanış | Use exactly the function name and signature given above. | Yukarıda verilen fonksiyon adını ve imzayı aynen kullan. |
| Görev | The function returns ... | Fonksiyon, ... döndürür. |
| Koşul | If ..., return X. | ... ise X döndür. |
| Hata | If ..., raise a TypeError. | ... ise TypeError fırlat. |

Hitap **"sen"** kipindedir (`yaz`, `döndür`), "siz" kipi (`yazınız`) kullanılmaz.

## 5. Türkiye'ye özgü görevler (G25–G36)

Bu görevlerde istem **kapsamı** söyler ama **kuralı** söylemez, çünkü modelin yerel kuralı bilip
bilmediğini ölçüyoruz.

| İstemde söylenir (kapsam) | İstemde söylenmez (kural) |
| --- | --- |
| Girdinin biçimi ("boşluk içerebilir") | Doğrulama algoritması (TC kimlik, IBAN, VKN) |
| Çıktının biçimi ("iki ondalık basamak") | Türkiye'ye özgü ayırıcılar, kodlar, harf sırası |
| Neyin dahil olmadığı ("dini bayramlar hariç") | Tatil günlerinin listesi |

İngilizce istemde Türkçe özel adlar İngilizce açıklamayla birlikte verilir:
`Turkish tax identification number (Vergi Kimlik Numarası, VKN)`.
