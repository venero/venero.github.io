def square_sum(x):
    def sq(a):
        return a**2
    sum = 0
    for i in range(x+1):
        sum += sq(i)
    return sum

n = 3
print(square_sum(n))
print(n*(n+1)*(2*n+1)//6)
