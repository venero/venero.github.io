L = [1, 2, 3]
L.append(L)
print(L)

print(id(L))
print(id(L[3]))
print(id(L[3][3][3]))
print(L is L[3])
