def applyFuns1(L, x):
    print("applyFuns1")
    for f in L:
        print(f(x))

applyFuns1([abs, int, float], -3.4)

def applyFuns2(L, x):
    print("applyFuns2")
    for f in L:
        print(f(x))
        x = f(x)

applyFuns2([abs, int, float], -3.4)
