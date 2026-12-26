def multiply1(a, b):
    result = 0
    while b > 0:
        result += a
        b -= 1
    return result

def multiply2(a, b):
    result = 0
    for i in range(b):
        result += a
    return result

def multiply3(a, b):
    if b == 1:
        return a
    else:
        return a + multiply3(a, b - 1)
    

print(multiply1(3,4))
print(multiply2(3,4))
print(multiply3(3,4))