x = 1
while True:
    if x%11 == 0 :
        if x%12 == 0 :
            break
    else:
        x = x + 1
print(str(x)+" is divisible by 11 and 12")
