s1 = {1, 2, 3, 4, 5}
s2 = {2, 4, 6, 8, 10}
print(6 in s1)
print(6 in s2)
print(s1 | s2)
print(s1 & s2)

print(s2)
s2.add(12)
s2.remove(2)
print(s2)

s1 |= s2
print(s1)
