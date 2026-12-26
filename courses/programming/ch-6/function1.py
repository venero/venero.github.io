def minus1(i):
    return i - 1

def applyToEach(L, f):
    for i in range(len(L)):
        L[i] = f(L[i])

L = [1, -2, 3.33]
print("L = " + str(L))
print("Apply abs to each element of L")
applyToEach(L, abs)
print("L = " + str(L))
print("Apply int to each element of L")
applyToEach(L, int)
print("L = " + str(L))
print("Apply minus1 to each element of L")
applyToEach(L, minus1)
print("L = " + str(L))
