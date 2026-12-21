def mean(elements:list):
    if len(elements) !=0:
        return round((sum(elements)/len(elements)), 2)
   
print(mean([1, 2, 3, 4, 5, 6, 7, 11]))