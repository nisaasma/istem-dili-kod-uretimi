from datetime import date

# (ay, gün) çiftleri - 2017'den beri geçerli sabit tarihli resmi tatiller
SABIT_TATILLER = {
    (1, 1),    # Yılbaşı
    (4, 23),   # Ulusal Egemenlik ve Çocuk Bayramı
    (5, 1),    # Emek ve Dayanışma Günü
    (5, 19),   # Atatürk'ü Anma, Gençlik ve Spor Bayramı
    (7, 15),   # Demokrasi ve Milli Birlik Günü
    (8, 30),   # Zafer Bayramı
    (10, 29),  # Cumhuriyet Bayramı
}


def resmi_tatil_mi(tarih: date) -> bool:
    return (tarih.month, tarih.day) in SABIT_TATILLER
