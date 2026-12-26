def findDivisors(n1, n2):
    divisors = ()
    count = 0
    for i in range(1, min(n1, n2) + 1):
        if n1 % i == 0 and n2 % i == 0:
            count, divisors = count + 1, divisors + (i,)
    return count, divisors

count, divisors = findDivisors(100, 200)
print(str(count) + " divisors: " + str(divisors))