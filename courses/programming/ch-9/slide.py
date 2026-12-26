def factorial(i):
    answer = 1
    while i >= 1:
        answer *= i
        i -= 1
    return answer

def linearSearch(L, x):
    for e in L:
        if e == x:
            return True
    return False

def init(L):
    for i in range(10):
        L.append(i)
L = [1,2,3,4]
init(L)
print(L)

L = []
for i in range(10):
    L.append(i)

def factorial(n):
    answer = 1
    while n > 1:
        answer *= n
        n -= 1
    return answer

def squareRootExhaustive(x, epsilon):
    step = epsilon**2
    ans = 0.0
    while abs(ans**2 - x) >= epsilon and ans*ans <= x:
        ans += step
    if ans*ans > x:
        raise ValueError
    return ans

def squareRootBi(x, epsilon):
    low = 0.0
    high = max(1.0, x)
    ans = (high + low)/2.0
    while abs(ans**2 - x) >= epsilon:
        if ans**2 < x:
            low = ans
        else:
            high = ans
        ans = (high + low)/2.0
    return ans

# 返回字符串s中所有数值之和
def addDigits(s):
    val = 0
    for c in s:
        val += int(c)
    return val

# 返回正整数x的阶乘
def fact(x):
    if x == 1:
        return 1
    else:
        return x*fact(x-1)

"""假设L1和L2是列表。
如果L1中的每个元素也在L2中出现，则返回True
否则返回False。"""
# 判断列表L1中的每个元素是否在L2中出现
def isSubset(L1, L2):
    for e1 in L1:
        matched = False
        for e2 in L2:
            if e1 == e2:
                matched = True
                break
        if not matched:
            return False
    return True

"""假设L1和L2是列表
返回一个不重复的列表，为L1和L2的交集"""
# 返回列表L1和L2的交集
def intersect(L1, L2):
    # 建立一个包含相同元素的列表
    tmp = []
    for e1 in L1:
        for e2 in L2:
            if e1 == e2:
                tmp.append(e1)
                break
    # 建立一个不重复的列表
    result = []
    for e in tmp:
        if e not in result:
            result.append(e)
    return result

print(type((1,2,3)))

L = [1,2,3]

L = [1,2,3,4,5,6,7,8,9,10]
global numCalls
def search(L, e):
    for i in range(len(L)):
        if L[i] == e:
            return True
    return False

search(L,7)

def search(L, e):
    for i in range(len(L)):
        if L[i] == e:
            return True
        if L[i] > e:
            return False
    return False


def search(L, e):
    def bSearch(L, e, low, high):
        #Decrements high – low
        if high == low:
            return L[low] == e
        mid = (low + high)//2
        if L[mid] == e:
            return True
        elif L[mid] > e:
            if low == mid: #nothing left to search
                return False
            else:
                return bSearch(L, e, low, mid - 1)
        else:
            return bSearch(L, e, mid + 1, high)
    if len(L) == 0:
        return False
    else:
        return bSearch(L, e, 0, len(L) - 1)

def selSort(L):
    start = 0
    while start != len(L):
        #检查后缀集合中的每个元素
        for i in range(start, len(L)):
            if L[i] < L[start]:
                #交换元素位置
                L[start], L[i] = L[i], L[start]
        start += 1

L=[1,2,3,4,5,6,7,8]

print(L[0:4])
print(L[4:])

start = 0
result = 0