def matris_dondur(matris):
    if not isinstance(matris, list):
        raise TypeError("Girdi bir liste olmalıdır.")
    if len(matris) == 0:
        raise ValueError("Matris boş olamaz.")
    
    n = len(matris)
    for satir in matris:
        if not isinstance(satir, list):
            raise TypeError("Matris satırları liste olmalıdır.")
        if len(satir) != n:
            raise ValueError("Girdi bir kare matris olmalıdır.")
        for eleman in satir:
            if not isinstance(eleman, int) or isinstance(eleman, bool):
                raise TypeError("Matris elemanları tamsayı olmalıdır.")
                
    # Saat yönünde 90 derece döndürme: satırları ters çevirip devriğini alma (transpose)
    dondurulmus = []
    for sutun_indeks in range(n):
        yeni_satir = [matris[satir_indeks][sutun_indeks] for satir_indeks in range(n - 1, -1, -1)]
        dondurulmus.append(yeni_satir)
        
    return dondurulmus