from collections import Counter


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    """nums listesindeki en sık tekrar eden k elemanı döndürür.

    Sıklık azalan sırada, eşitlik durumunda sayı değeri artan sırada (küçük önce)
    sıralanır. Geçersiz tiplerde TypeError fırlatır.
    """
    if not isinstance(nums, list):
        raise TypeError("nums parametresi bir liste (list) olmalıdır.")

    # Python'da bool sınıfı int'ten türediği için True/False değerlerini hariç tutuyoruz.
    if any(isinstance(x, bool) or not isinstance(x, int) for x in nums):
        raise TypeError("nums listesindeki tüm elemanlar tam sayı (int) olmalıdır.")

    if isinstance(k, bool) or not isinstance(k, int):
        raise TypeError("k parametresi bir tam sayı (int) olmalıdır.")

    if k <= 0:
        return []

    counts = Counter(nums)

    # -freq: sıklığa göre azalan sıra
    # val: eşit sıklıkta sayıya göre artan sıra (küçük önce)
    ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))

    return [num for num, _ in ranked[:k]]
