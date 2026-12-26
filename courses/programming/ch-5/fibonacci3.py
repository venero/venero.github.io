import math

def fib(n):
    sqrt5 = math.sqrt(5)
    n += 1
    return (math.pow(1 + sqrt5, n) - \
            math.pow(1 - sqrt5, n)) / \
                (sqrt5 * math.pow(2, n))

print("fib(6) = " + str(round(fib(6))))
