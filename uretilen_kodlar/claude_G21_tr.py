from collections import Counter


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    """
    nums içindeki en sık geçen k elemanı döndürür.

    Sıralama:
      1. Sıklığa göre azalan
      2. Sıklıklar eşitse sayının kendisine göre artan (küçük sayı önce)

    Geçersiz girdide TypeError fırlatır:
      - nums bir list değilse
      - nums içinde int olmayan bir eleman varsa (bool kabul edilmez)
      - k bir int değilse (bool kabul edilmez)
      - k negatifse

    k, farklı eleman sayısından büyükse tüm farklı elemanlar sıralı döner.
    k == 0 ise boş liste döner.
    """
    # nums doğrulaması
    if not isinstance(nums, list):
        raise TypeError(f"nums bir list olmalı, {type(nums).__name__} verildi")
    for i, x in enumerate(nums):
        # bool, int'in alt sınıfı olduğu için ayrıca dışlanır
        if isinstance(x, bool) or not isinstance(x, int):
            raise TypeError(
                f"nums[{i}] bir int olmalı, {type(x).__name__} verildi"
            )

    # k doğrulaması
    if isinstance(k, bool) or not isinstance(k, int):
        raise TypeError(f"k bir int olmalı, {type(k).__name__} verildi")
    if k < 0:
        raise TypeError(f"k negatif olamaz, {k} verildi")

    if k == 0 or not nums:
        return []

    counts = Counter(nums)
    ordered = sorted(counts, key=lambda n: (-counts[n], n))
    return ordered[:k]