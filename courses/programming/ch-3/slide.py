# Find the cube root of a perfect cube
x = -27
ans = 0
while ans**3 < x:
    ans = ans + 1
if ans**3 != x:
    print(x, 'is not a perfect cube')
else:
    print('Cube root of', x, 'is', ans)


x = 4
for i in range(0, x):
    print(i)

print()

input = '12345678'
# index: 01234567


print((2.0 - 1.0) == 1.0)

for i in range(-1):
    print(i)

print(0.3 - 0.2 == 0.1)

x = 0
while x < 4:
    print(x)
    x = x + 1
    
for i in range(0,-1,1):
    print(i)

print(type(range(0,-1)))

x = 1
while x%11 != 0 or x%12 != 0:
    x = x + 1

print(str(x)+" is divisible by 11 and 12")

for i in range(0, -1, 1):
    print(i)

print("abcde"[0:4])

print(2.4-1.2)
print((2.4 - 1.2) == 1.2)