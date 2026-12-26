def sortTwice(x, y, z):
    if x > y:
        x, y = y, x
    if y > z:
        y, z = z, y
    if z % 2 == 1:
        return z
    elif y % 2 == 1:
        return y
    elif x % 2 == 1:
        return x
    else:
        return None

res = sortTwice(6, 5, 3)
print("Result: " + str(res))
