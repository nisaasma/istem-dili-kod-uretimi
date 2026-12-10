def turkce_buyuk_harf(metin: str) -> str:
    """
    Verilen metni Türkçe dil kurallarına göre büyük harfe çevirir.

    Python'un yerleşik str.upper() metodu dilden bağımsız çalışır ve
    Türkçede yanlış sonuç verir: 'i' harfini 'I' yapar ('İ' olması gerekir).
    Bu yüzden Türkçeye özgü dönüşümler önce elle yapılır, kalan harfler
    için str.upper() kullanılır.

    Harf olmayan karakterler (rakamlar, boşluklar, noktalama) değişmez.
    """
    if not isinstance(metin, str):
        raise TypeError("metin parametresi str türünde olmalıdır")

    # Türkçeye özgü eşlemeler
    ozel_donusumler = str.maketrans({
        "i": "İ",   # noktalı küçük i  -> noktalı büyük İ
        "ı": "I",   # noktasız küçük ı -> noktasız büyük I
    })

    # Önce özel harfleri çevir, ardından geri kalanını standart upper ile büyüt.
    # (ç, ğ, ö, ş, ü, â, î, û gibi harfler str.upper() ile doğru çevrilir.)
    return metin.translate(ozel_donusumler).upper()


if __name__ == "__main__":
    ornekler = [
        "istanbul",
        "ılık bir rüzgâr",
        "Çiğdem'in 3 kedisi var!",
        "şoför ığdır'a gitti.",
        "iyi günler, 2026",
        "",
    ]
    for s in ornekler:
        print(f"{s!r:30} -> {turkce_buyuk_harf(s)!r}")