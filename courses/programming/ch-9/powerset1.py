def genPowerset(L):
    powerset = []
    if len(L) == 0:
        return [[]]
    smaller = genPowerset(L[:-1])
    extra = L[-1:]
    new = []
    for small in smaller:
        new.append(small + extra)
    return smaller + new
    
l = genPowerset(['a', 'b', 'c'])
for e in l:
    print(e)