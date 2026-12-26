def findExtremeDivisors(n1, n2):
    minVal, maxVal = None, None
    for i in range(2, min(n1, n2) + 1):
        if n1 % i == 0 and n2 % i == 0:
            if minVal == None:
                minVal = i
            maxVal = i
    return (minVal, maxVal)

minDivisor, maxDivisor = findExtremeDivisors(100, 200)
print("Minimum divisor: " + str(minDivisor))
print("Maximum divisor: " + str(maxDivisor))
