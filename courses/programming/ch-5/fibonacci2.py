def fib(n):
    memo = [1, 1]
    for i in range(2, n + 1):
        memo.append(memo[i-1] + memo[i-2])
    return memo[n]

print("fib(6) = " + str(fib(6)))
