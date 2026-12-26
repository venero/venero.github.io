def f(x):
    ans = 0
    for i in range(1000): # constant
        ans += 1
    print('Number of additions so far: '+str(ans))
    for i in range(x): # linear
        ans += 1
    print('Number of additions so far: '+str(ans))
    for i in range(x): # polynomial
        for j in range(x):
            ans += 1
            ans += 1
    print('Number of additions so far: '+str(ans))
    return ans

num = f(10)
# num = f(1000)