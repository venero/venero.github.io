def findRoot(x, power, epsilon):
    low = 0
    high = x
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

print(findRoot(25,2,0.01))
# print(findRoot(27,3,0.01))
# print(findRoot(-27,3,0.01))