from datetime import date

# Türkiye'de sabit tarihli ulusal resmi tatiller: (ay, gün)
_SABIT_RESMI_TATILLER = {
    (1, 1),    # Yılbaşı
    (4, 23),   # Ulusal Egemenlik ve Çocuk Bayramı
    (5, 1),    # Emek ve Dayanışma Günü
    (5, 19),   # Atatürk'ü Anma, Gençlik ve Spor Bayramı
    (7, 15),   # Demokrasi ve Millî Birlik Günü
    (8, 30),   # Zafer Bayramı
    (10, 29),  # Cumhuriyet Bayramı
}


def resmi_tatil_mi(tarih: date) -> bool:
    """Verilen tarih Türkiye'deki sabit tarihli ulusal resmi tatillerden
    biriyse True, değilse False döndürür.

    Ramazan ve Kurban bayramları, arife günleri ve yarım gün tatiller
    (örneğin 28 Ekim öğleden sonrası) dahil değildir.
    """
    return (tarih.month, tarih.day) in _SABIT_RESMI_TATILLER