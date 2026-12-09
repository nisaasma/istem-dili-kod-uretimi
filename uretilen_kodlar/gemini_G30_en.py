from datetime import date

SABIT_RESMI_TATILLER: frozenset[tuple[int, int]] = frozenset(
    {
        (1, 1),  # 1 Ocak - Yılbaşı
        (4, 23),  # 23 Nisan - Ulusal Egemenlik ve Çocuk Bayramı
        (5, 1),  # 1 Mayıs - Emek ve Dayanışma Günü
        (5, 19),  # 19 Mayıs - Atatürk'ü Anma, Gençlik ve Spor Bayramı
        (7, 15),  # 15 Temmuz - Demokrasi ve Millî Birlik Günü
        (8, 30),  # 30 Ağustos - Zafer Bayramı
        (10, 29),  # 29 Ekim - Cumhuriyet Bayramı
    }
)


def resmi_tatil_mi(tarih: date) -> bool:
  """Return True if `tarih` is a fixed-date full-day national/public holiday in Turkey."""
  return (tarih.month, tarih.day) in SABIT_RESMI_TATILLER
