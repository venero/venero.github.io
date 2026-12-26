def f(x): # x: formal parameter
    y = 1
    x = x + y
    print('x = ' + str(x))
    return x

x = 3
y = 2
z = f(x) # x: actual parameter
print('z = ' + str(z))
print('x = ' + str(x))
print('y = ' + str(y))