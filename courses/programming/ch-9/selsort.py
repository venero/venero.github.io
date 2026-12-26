def selSort(L):
    for i in range(len(L) - 1):
        minIndex = i
        for j in range(i + 1, len(L)):
            if L[j] < L[minIndex]:
                minIndex = j
        if i != minIndex:
            L[i], L[minIndex] = L[minIndex], L[i]
    return L

L = [7,4,1,5,8,0,3,2,6,9]
selSort(L)
print(L)