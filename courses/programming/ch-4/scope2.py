def f(x):
    def g():
        x = 'abc'
        print('x = '+str(x))
    def h():
        z = x
        print('z = '+str(z))
    x = x + 1
    print('x = '+str(x))
    h()
    g()
    print('x = '+str(x))
    return g
x = 3
z = f(x)
print('x = '+str(x))
print('z = '+str(z))
z()