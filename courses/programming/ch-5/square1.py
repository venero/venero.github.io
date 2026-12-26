def square(n):
    tail = lambda n: 2 * n - 1
    if n == 1:
        return 1
    else:
        return square(n-1) + tail(n)

print(square(4))
