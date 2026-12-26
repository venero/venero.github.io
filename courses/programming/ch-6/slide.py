t1 = ()
t2 = (1, "two", 3)
print(t1)
print(t2)

t1 = (1, "two", 3)
t2 = (t1, "four")
print(t1 + t2)
print((t1 + t2)[3])
print((t1 + t2)[2:5])
t3 = ("5",)
print(t1 + t2 + t3)

type(3)
type(3.0)
type(None)

print(type(True))

t0 = ("Zhang San", "Li Si")
print(t0)

result = ("Zhang San", "Li Si")
e = ("Zhang San", "Li Si")
result = result + (e,)


print(type(range(0, 7, 2)))

print(range(2, 6))

print(range(10)[2:6][2])

print(range(0, 7, 2) == range(0, 8, 2))

print(range(0, 7, 2) == range(6, -1, -2))

# t1 = (1,2,3)
# t1[1] = 'new'

L1 = [[]] * 2
L2 = [[], []]
print(L1)
print(L1)
print(L2)
for i in range(len(L1)):
    L1[i].append(i)
    L2[i].append(i)
print("L1 =", L1, "but", "L2 =", L2)

d = {1: 1, 2: 2, 3: 3, 4: 4, 4: 5}
print(type(d))
print(d)

print(type(abs))

# newL1 = L1
# for e1 in newL1:

for i in map(abs, [1, -2, 3, -4]):
    print(i)

L1 = [1, 28, 36]
L2 = [2, 57, 9]
for i in map(min, L1, L2):
    print(i)

L1 = [11, 22]
L2 = [33, 44]
for i in map(min, L1, L2):
    print(i)

print("?")

x, y = 1, 2
x, y = (3, 4)
(x, y) = (5, 6)
a, b, c = "xyz"
print(x)
print(y)

a, b = 1, 0
a, b, a = 2, a, 3
print(a, b)

print("%.2f" % 1.2345)
print(round(1.2345, 2))

L1 = [1, 2, 5, 2, 3]
print(L1)
L1.remove(2)
print(L1)

print("abc"[0:2])


t3 = 4, 5
print(type(t3))

print("%.2f" % 4.5678)

print(round(4.5678, 2))

print(int(4.5678))

print(range(5)[1:3][1])

print("%.0f" % 1.6345)
print(round(1.6345, 0))


s = "\\^_^/"
s += str(len(s))
print(s)