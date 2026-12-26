def partition(L, start, end):
    pivot = L[end]
    next = start
    for i in range(start,end):
        if L[i] < pivot:
            L[next], L[i] = L[i], L[next]
            next += 1
    L[next], L[end] = L[end], L[next]
    return next

def quickSort(L, start, end):
    if start < end:
        pivot = partition(L, start, end)
        quickSort(L, start, pivot - 1)
        quickSort(L, pivot + 1, end)
    return L

L = [7,4,1,5,8,0,3,2,6,9]
print(quickSort(L, 0, len(L)-1))