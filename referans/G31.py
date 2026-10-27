def turkce_buyuk_harf(metin: str) -> str:
    # Python'un upper() fonksiyonu "i" harfini "I" yapar; Türkçede "İ" olmalı.
    # Bu yüzden önce i/ı harflerini elle çevirip geri kalanını upper()'a bırakırız.
    return metin.replace("i", "İ").replace("ı", "I").upper()
