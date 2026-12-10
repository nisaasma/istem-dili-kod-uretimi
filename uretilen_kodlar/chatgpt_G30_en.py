from datetime import date

def resmi_tatil_mi(tarih: date) -> bool:
    resmi_tatiller = {
        (1, 1),    # Yılbaşı
        (4, 23),   # Ulusal Egemenlik ve Çocuk Bayramı
        (5, 1),    # Emek ve Dayanışma Günü
        (5, 19),   # Atatürk'ü Anma, Gençlik ve Spor Bayramı
        (7, 15),   # Demokrasi ve Milli Birlik Günü
        (8, 30),   # Zafer Bayramı
        (10, 29),  # Cumhuriyet Bayramı
    }

    return (tarih.month, tarih.day) in resmi_tatiller