a, b = 11, 12

x = 1
while True:
    if x%a == 0 and x%b == 0 :
        break
    x = x + 1
print(str(x)+" is divisible by "+str(a)+" and "+str(b))