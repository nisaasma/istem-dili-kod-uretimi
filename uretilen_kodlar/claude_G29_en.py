from decimal import Decimal, ROUND_HALF_UP


def tl_bicimlendir(tutar: float) -> str:
    """Format an amount as Turkish Lira, e.g. 1234567.891 -> '1.234.567,89 ₺'."""
    # Use Decimal so that values like 2.675 round to 2.68 as expected
    miktar = Decimal(str(tutar)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    if miktar == 0:
        miktar = abs(miktar)  # stops -0.0 from showing as "-0,00"

    # Start with the English format "1,234,567.89", then swap the separators
    metin = f"{miktar:,.2f}"
    metin = metin.replace(",", "\x00").replace(".", ",").replace("\x00", ".")

    return f"{metin} ₺"