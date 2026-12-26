sum = 0
n = 1

while (n <= 10):
    if n % 2 == 0:
        n += 1
        continue
    sum += n
    n += 1

print("sum =", sum)