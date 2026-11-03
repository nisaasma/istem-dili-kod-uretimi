# Kaynak Listesi: İlgili Çalışmalar (Related Work)

## 1. Doğal Dilin Kod Üretimine Etkisi
| Kaynak | Yıl / Yayın | Diller | Ne Buldu? | Bizim İçin Önemi |
|---|---|---|---|---|
| Afrin vd. (*Multilingual Prompts*) | 2026, arXiv:2607.14816 | EN, ZH, HI, ES, IT | 460 görev, 3 model. İngilizce her zaman en iyi değil; etki modele ve dile göre değişiyor. Değişken adları İngilizce kalıyor, string/yorumlar karışıyor. | En güncel çalışma. 4. araştırma sorumuz (dil karışımı) için doğrudan karşılaştırma zemini. |
| Peng vd. (*HumanEval-XL*) | 2024, LREC-COLING (s. 8383-8394) | 23 dil (Türkçe dahil) | 80 problem, 12 dil. GPT-4 Python'da İngilizce: %82,50, Türkçe: %73,75. Türk dilleri ortalamanın altında. | Türkçede düşüşü gösteren ön bulgu. Ancak modeller eski (GPT-4/3.5) ve çeviriler makine çevirisi. |
| Raihan vd. (*mHumanEval*) | 2025, NAACL (s. 11432-11461) | 200+ dil | HumanEval'ı makine çevirisiyle 200+ dile taşımış, 15 dil için uzman çevirisi var. | Düşük kaynaklı dillerin durumunu gösteriyor. |
| Wang vd. (*Multi-Lingual Bias*) | 2024, arXiv:2404.19368 | EN, ZH | 9 model. Çince istemler Pass@1'i en az %13 düşürüyor. | "İngilizce dışı istem = daha kötü kod" hipotezimizin net kaynağı. |
| Jiang vd. (*Linguistic Bias*) | 2024/2025, arXiv:2406.00602 | EN, ZH | 52 Python sorusu, 10 model. Görevlerin %12'sinde doğruluk dile göre değişiyor. | 36 görevlik ölçeğimizle anlamlı sonuç alınabileceğinin kanıtı. |
| Tokumasu vd. (*IPSJ*) | 2024, IPSJ SIG-SE | EN, JA, ZH | AtCoder ve LeetCode'da en iyi model de istem dili de platforma göre değişiyor. | Dil farkının geliştiricileri dezavantajlı duruma düşürdüğü argümanı (Giriş için motivasyon). |

## 2. Türkçe ve Dil Modelleri
| Kaynak | Yıl / Yayın | Ne Yaptı? | Bizim İçin Önemi |
|---|---|---|---|
| Uluırmak & Kurban (*Turkish Flutter*) | 2025, SAUCIS 8(4), s. 637-650 | Türkçe Flutter soru-cevap verisiyle 3B/4B modellere ince ayar. Doğruluk %30-70'ten %80-90'a çıkmış. | Türkçenin kod üretiminde düşük kaynaklı sayıldığını ve temel modellerin zayıf kaldığını gösteren yerli kaynak. |
| Öztürk & Carus (*Turkish Instructions*) | 2025, TJMCS 17(2), s. 519-526 | LLaMA2, LLaMA3 ve Phi3'e Türkçe talimatlarla kod üretimi ince ayarı. | Türkçe talimatların model çıktısına etkisini inceleyen yerli kaynak. |
| Toraman vd. (*TurkBench*) | 2026, SIGTURK (s. 126-154) | 21 alt görevden oluşan Türkçe LLM benchmark'ı; kültürel ve dilbilgisi testleri. | Türkiye'ye özgü kural ve yerel bilginin modeller için ayrı bir zorluk olduğunu destekliyor. |

## 3. Değerlendirme Yöntemi ve Yazılım Mühendisliği
| Kaynak | Yıl / Yayın | Ne Yaptı? | Bizim İçin Önemi |
|---|---|---|---|
| Chen vd. (*HumanEval / Codex*) | 2021, arXiv:2107.03374 | HumanEval veri seti ve Pass@k metriğini tanıttı. | Metot altyapımız (fonksiyon imzası + birim test). |
| Austin vd. (*MBPP*) | 2021, arXiv:2108.07732 | 974 temel Python görevinden oluşan benchmark. | G13-G24 görevlerimiz için HumanEval'e tamamlayıcı standart kaynak. |
| Liu vd. (*EvalPlus*) | 2023, NeurIPS | HumanEval testlerini 80 katına çıkardı; pass@k %19-28 düştü. | Az testin yanıltıcı olduğunu, görev başı çoklu test yazma gerekçemizi kanıtlıyor. |
| Katzy vd. (*Non-English Dev Support*) | 2026, arXiv (TU Delft) | 5 modelde Felemenkçe, Yunanca, Lehçe, Çince kod yorumu üretimi; 12.500 yorum analizi. | Dil karışımı analizimizi ve otomatik araçların yetersizliğini gerekçelendiriyor. |

## 4. Kod Kalitesi ve Statik Analiz (Ceren'in Katkısı)
| Kaynak | Yıl / Yayın | Ne Yaptı? | Bizim İçin Önemi |
|---|---|---|---|
| Siddiq & Santos (*Quality of AI Code*) | 2022, IEEE SCAM | LLM tarafından üretilen kodları Pylint ve Bandit ile analiz etti; kod kokularını (code smells) ve güvenlik açıklarını inceledi. | Deneyimizde statik analiz aracı olarak Pylint kullanmamızın doğrudan akademik referansı. |
| Yetiştiren vd. (*Evaluating Code Quality*) | 2023, arXiv:2304.10778 | GitHub Copilot ve LLM'lerin ürettiği kodların kalitesini SonarQube kullanarak geçerlilik, doğruluk ve sürdürülebilirlik boyutlarında değerlendirdi. | Türkçe ve İngilizce istemlerle üretilen kodların kod standartları ve kalitesi açısından karşılaştırılmasının savunma zemini. |

---

### Bizim Farkımız (Özgün Değer)
1. **Türkiye'ye Özgü Görevler (G25–G36):** Kültürel ve yerel kuralların (TC Kimlik algoritması, IBAN çözümleme vb.) istem diliyle etkileşimi bildiğimiz kadarıyla ilk kez kapsamlı olarak ölçülüyor.
2. **Elle Yapılmış Kontrollü Çeviri:** Makine çevirisi yerine sıkı çeviri kurallarıyla hazırlanmış görevler.
3. **2026 Güncel Modelleri:** Önceki Türkçe çalışmalarının eski GPT-3.5/4 sınırını aşması.
4. **Kod Kalitesi ve Dil Karışımı Analizi:** Yalnızca test geçme oranı değil; Pylint puanı, siklomatik karmaşıklık ve değişken adı/yorum dili analizi.