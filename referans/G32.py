ALFABE = "abcçdefgğhıijklmnoöprsştuüvyz"


def turkce_sirala(kelimeler: list[str]) -> list[str]:
    # Her kelimeyi, harflerinin Türk alfabesindeki sıra numaralarından oluşan
    # bir listeye çevirip ona göre sıralarız. Python'un varsayılan sıralaması
    # Unicode kodlarına göre yapar ve ç, ğ, ı, ö, ş, ü harflerini sona atar.
    return sorted(kelimeler, key=lambda k: [ALFABE.index(h) for h in k])
