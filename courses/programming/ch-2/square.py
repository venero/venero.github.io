x = 3

ans = 0  # Current value: 0
left = x # Current value: 3
while(left!=0):
    ans += x
    left -= 1
    
print(str(x)+"*"+str(x)+"="+str(ans))