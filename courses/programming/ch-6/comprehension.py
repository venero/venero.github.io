L1 = [x**2 for x in range(1, 7)]
print(L1)

L2 = [x**0.5 for x in L1 if x%2 == 1]
print(L2)
