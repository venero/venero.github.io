L1 = [1, 2, 3]
L2 = [4, 5, 6]

L3 = L1 + L2
print("L3 =", L3)
print("L3's id = " + str(id(L3)))
L3 = L2 + L1
print("L3 =", L3)
print("L3's id = " + str(id(L3)))

print("L1's id = " + str(id(L1)))
L1.extend(L2)
print("L1 =", L1)
print("L1's id = " + str(id(L1)))
L1.append(L2)
print("L1 =", L1)
print("L1's id = " + str(id(L1)))
