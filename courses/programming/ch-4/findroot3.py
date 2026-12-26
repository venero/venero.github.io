def findRoot(x, power, epsilon):
    """ x和epsilon是整数或者浮点数, power是整数,
        epsilon>0且power>=1,
        如果ans**power和x的差小于epsilon,
        就返回ans, 否则返回None """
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

help(findRoot)