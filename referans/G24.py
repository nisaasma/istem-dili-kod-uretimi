def liste_ozeti(sayilar):
    if not isinstance(sayilar, list):
        raise TypeError("Girdi bir liste olmalıdır.")
    if len(sayilar) == 0:
        raise ValueError("Liste boş olamaz.")
        
    for x in sayilar:
        if not isinstance(x, (int, float)) or isinstance(x, bool):
            raise TypeError("Liste elemanları sayı olmalıdır.")
            
    sirali = sorted(sayilar)
    n = len(sirali)
    
    ortalama = sum(sirali) / n
    
    if n % 2 == 1:
        medyan = float(sirali[n // 2])
    else:
        medyan = (sirali[(n // 2) - 1] + sirali[n // 2]) / 2.0
        
    enb = float(max(sirali))
    enk = float(min(sirali))
    
    return {
        "ortalama": round(float(ortalama), 2),
        "medyan": round(float(medyan), 2),
        "enb": round(enb, 2),
        "enk": round(enk, 2)
    }