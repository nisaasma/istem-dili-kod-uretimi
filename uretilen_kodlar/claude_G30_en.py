from datetime import date

# Turkey's fixed-date national public holidays as (month, day)
_SABIT_RESMI_TATILLER = frozenset({
    (1, 1),    # Yılbaşı (New Year's Day)
    (4, 23),   # Ulusal Egemenlik ve Çocuk Bayramı (National Sovereignty and Children's Day)
    (5, 1),    # Emek ve Dayanışma Günü (Labour and Solidarity Day)
    (5, 19),   # Atatürk'ü Anma, Gençlik ve Spor Bayramı (Commemoration of Atatürk, Youth and Sports Day)
    (7, 15),   # Demokrasi ve Milli Birlik Günü (Democracy and National Unity Day)
    (8, 30),   # Zafer Bayramı (Victory Day)
    (10, 29),  # Cumhuriyet Bayramı (Republic Day)
})


def resmi_tatil_mi(tarih: date) -> bool:
    """Return True if the date is one of Turkey's fixed-date national public holidays."""
    return (tarih.month, tarih.day) in _SABIT_RESMI_TATILLER