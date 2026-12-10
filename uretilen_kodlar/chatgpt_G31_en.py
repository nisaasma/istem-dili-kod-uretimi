def turkce_buyuk_harf(metin: str) -> str:
    ceviri = str.maketrans({
        'i': 'İ',
        'ı': 'I'
    })
    return metin.translate(ceviri).upper()