x = 25
epsilon = 0.01
low = 0.0
high = max(1.0, x)
ans = (high + low)/2.0

numGuesses = 0
while abs(ans**2 - x) >= epsilon:
    print('low='+str(low)+' ans='+str(ans)+' high='+str(high))
    if ans**2 < x:
        low = ans
    else:
        high = ans
    ans = (high + low)/2.0
    numGuesses += 1
print('numGuesses = '+str(numGuesses))

print(str(ans)+' is close to square root of '+str(x))