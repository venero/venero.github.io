numL, numB = 0, 0

def linearSearch(L, e):
    global numL
    for i in range(len(L)):
        numL += 1
        if L[i] == e:
            return True
        if L[i] > e:
            return False
    return False

def binarySearch(L, e):
    def bSearch(L, e, low, high):
        global numB
        numB += 1
        # Decrements high – low
        if high == low:
            return L[low] == e
        mid = (low + high)//2
        if L[mid] == e:
            return True
        elif L[mid] > e:
            if low == mid: # nothing left to search
                return False
            else:
                return bSearch(L, e, low, mid - 1)
        else:
            return bSearch(L, e, mid + 1, high)
    if len(L) == 0:
        return False
    else:
        return bSearch(L, e, 0, len(L) - 1)

print("i\tLinear\tBinary")
L = list(range(15))
for i in L:
    numL, numB = 0, 0
    linearSearch(L, i)
    binarySearch(L, i)
    print(str(i)+"\t"+str(numL)+"\t"+str(numB))