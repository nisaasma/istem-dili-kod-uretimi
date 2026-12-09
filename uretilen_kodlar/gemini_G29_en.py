def tl_bicimlendir(tutar: float) -> str:
    """Format a non-negative amount using Turkish number formatting and the ₺ symbol."""
    if tutar < 0:
        raise ValueError("tutar must be zero or positive")

    # Format with US separators first, then swap ',' and '.'
    formatted = f"{tutar:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"{formatted} ₺"
