def insSort(L):
    for i in range(1, len(L)):
        preIndex = i-1
        current = L[i]
        while preIndex >= 0 and L[preIndex] > current:
            L[preIndex+1] = L[preIndex]
            preIndex -= 1
        L[preIndex+1] = current
    return L

L = [7,4,1,5,8,0,3,2,6,9]
insSort(L)
print(L)
