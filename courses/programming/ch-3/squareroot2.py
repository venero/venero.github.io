x = 25
epsilon = 0.01
ans = x/2

numGuesses = 0
while abs(ans**2 - x) >= epsilon:
    ans = ans - (((ans**2) - x)/(2*ans))
    numGuesses += 1
print('numGuesses = '+str(numGuesses))

print(str(ans)+' is close to square root of '+str(x))