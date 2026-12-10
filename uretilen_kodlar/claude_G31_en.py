def turkce_buyuk_harf(metin: str) -> str:
    """
    Convert Turkish text to uppercase using Turkish letter rules.

    In Turkish the dotted and dotless i are separate letters:
        i -> İ   (dotted:   'i' -> 'İ', U+0130)
        ı -> I   (dotless:  'ı' -> 'I')
    Python's str.upper() turns 'i' into 'I', which is wrong for Turkish.
    So 'i' is replaced first, and str.upper() handles every other letter
    (ç->Ç, ğ->Ğ, ö->Ö, ş->Ş, ü->Ü, ı->I, ...).
    Digits, spaces and punctuation have no uppercase form, so they stay as they are.
    """
    if not isinstance(metin, str):
        raise TypeError("metin bir str olmalıdır")

    return metin.replace("i", "İ").upper()


if __name__ == "__main__":
    testler = {
        "istanbul": "İSTANBUL",
        "ılık": "ILIK",
        "çiğdem şükrü öğün": "ÇİĞDEM ŞÜKRÜ ÖĞÜN",
        "Iğdır'da 3 gün kaldık, değil mi?": "IĞDIR'DA 3 GÜN KALDIK, DEĞİL Mİ?",
        "İzmir": "İZMİR",
        "": "",
        "123 !?.,-": "123 !?.,-",
    }
    for girdi, beklenen in testler.items():
        sonuc = turkce_buyuk_harf(girdi)
        assert sonuc == beklenen, f"{girdi!r}: {sonuc!r} != {beklenen!r}"
    print("Tüm testler geçti.")