def selSort(L):
    start = 0
    while start != len(L):
        for i in range(start, len(L)):
            if L[i] < L[start]:
                L[start], L[i] = L[i], L[start]
        start += 1

L = [7,4,1,5,8,0,3,2,6,9]
selSort(L)
print(L)