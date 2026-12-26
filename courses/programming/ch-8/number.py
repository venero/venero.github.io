def isNumber(s):
    try:
        n = float(s)
    except:
        return False
    else:
        return True

print(isNumber("0"))
print(isNumber("c"))
print(isNumber("."))