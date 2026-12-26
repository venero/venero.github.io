def getBinaryRep(n, numDigits):
    result = ''
    while n > 0:
        result = str(n%2) + result
        n = n//2
    for i in range(numDigits - len(result)):
        result = '0' + result
    return result
def genPowerset(L):
    powerset = []
    for i in range(0, 2**len(L)):
        binStr = getBinaryRep(i, len(L))
        subset = []
        for j in range(len(L)):
            if binStr[j] == '1':
                subset.append(L[j])
        powerset.append(subset)
    return powerset

l = genPowerset(['a', 'b', 'c'])
for e in l:
    print(e)