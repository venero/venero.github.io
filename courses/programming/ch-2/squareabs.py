x = -3
n = abs(x)

ans = 0  # Current value: 0
left = n # Current value: 3
while(left!=0):
    ans = ans + n
    left = left - 1

print(str(x)+"*"+str(x)+"="+str(ans))