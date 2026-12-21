def mean(elements:list):

    """
    Funksiya o'rtacha qiymat qaytaradi 
    agar bo'sh bo'lsa 0 qaytaradi
    """

    if len(elements) !=0:
        return round((sum(elements)/len(elements)), 2)

    else: return 0

print(mean([1, 2, 3, 4, 5]))

