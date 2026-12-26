def copy(L1, L2):
    while len(L2)>0:
        L2.pop()
    for e in L1:
        L2.append(e)

L1 = [1,2,3]
L2 = [4,5,L1]
copy(L2, L1)
print(L1)