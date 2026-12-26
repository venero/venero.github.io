def findRoot(x, power, epsilon):
    if x < 0 and power%2 == 0:
        return None
    low = min(-1, x)
    high = max(1, x)
    ans = (high + low)/2.0
    numGuesses = 0
    while abs(ans**power - x) >= epsilon:
        if ans**power < x:
            low = ans
        else:
            high = ans
        ans = (high + low)/2.0
        numGuesses += 1
        if (numGuesses>10000):
            return None
    return ans

print(findRoot(0.25,2,0.01))
# print(findRoot(125,3,0.01))
# print(findRoot(-0.125,3,0.01))