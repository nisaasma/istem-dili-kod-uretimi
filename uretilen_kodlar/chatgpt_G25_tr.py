def tc_kimlik_gecerli_mi(tc: str) -> bool:
    if not isinstance(tc, str):
        return False

    if len(tc) != 11 or not tc.isdigit():
        return False

    if tc[0] == '0':
        return False

    rakamlar = [int(r) for r in tc]

    tekler_toplami = sum(rakamlar[0:9:2])
    ciftler_toplami = sum(rakamlar[1:8:2])

    onuncu_rakam = ((tekler_toplami * 7) - ciftler_toplami) % 10

    if rakamlar[9] != onuncu_rakam:
        return False

    on_birinci_rakam = sum(rakamlar[:10]) % 10

    if rakamlar[10] != on_birinci_rakam:
        return False

    return True