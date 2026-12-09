from datetime import date

SABIT_RESMI_TATILLER: set[tuple[int, int]] = {
    (1, 1),    # Yılbaşı (1 Ocak)
    (4, 23),   # Ulusal Egemenlik ve Çocuk Bayramı (23 Nisan)
    (5, 1),    # Emek ve Dayanışma Günü (1 Mayıs)
    (5, 19),   # Atatürk'ü Anma, Gençlik ve Spor Bayramı (19 Mayıs)
    (7, 15),   # Demokrasi ve Millî Birlik Günü (15 Temmuz)
    (8, 30),   # Zafer Bayramı (30 Ağustos)
    (10, 29),  # Cumhuriyet Bayramı (29 Ekim)
}


def resmi_tatil_mi(tarih: date) -> bool:
    """Verilen tarihin Türkiye'deki sabit tarihli ulusal resmi tatillerden biri olup olmadığını döndürür."""
    if not isinstance(tarih, date):
        raise TypeError("tarih parametresi bir datetime.date nesnesi olmalıdır.")
    return (tarih.month, tarih.day) in SABIT_RESMI_TATILLER
