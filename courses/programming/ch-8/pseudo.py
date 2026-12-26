def isBigger(x, y):
    """假设x和y是整数
    如果x小于y则返回True，否则返回False。"""


def sqrt(x, epsilon):
        """假设x和epsilon是浮点数，x >= 0，epsilon > 0
        如果存在满足x-epsilon <= result*result <= x+epsilon的result，就返回result"""

def copy(L1, L2):
    """假设L1和L2是列表，使L2和L1元素相同"""
    删除L2中的所有元素
        删除L2的第一个元素
    向空列表L2添加L1的元素
        L2.append(e)

copy(L, L)

def abs(x):
    """假设x是整数
    如果x>=0返回x，否则返回-x"""
    if x < -1:
        return -x
    else:
        return x

if doStep1() == ERROR1:
    # Deal with error #1
elif doStep2() == ERROR:
    # Deal with error #2
elif doStep3() == ERROR:
    # Deal with error #3

raise exceptionName(arguments)

assert Boolean expression