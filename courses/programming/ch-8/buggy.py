def isPal(x):
    temp = x
    temp.reverse
    if temp == x:
        return True
    else:
        return False

def buggy(s,n):
    for i in range(n):
        result = []
        result.append(s[i])
    if isPal(result):
        print('Yes')
    else:
        print('No')

buggy('abcd',3)