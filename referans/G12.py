def longest_common_prefix(words: list) -> str:
    if not isinstance(words, list):
        raise TypeError("words bir liste olmalı")
    for kelime in words:
        if not isinstance(kelime, str):
            raise TypeError("listedeki tüm elemanlar string olmalı")
    if not words:
        return ""
    onek = words[0]
    for kelime in words[1:]:
        while not kelime.startswith(onek):
            onek = onek[:-1]
    return onek
