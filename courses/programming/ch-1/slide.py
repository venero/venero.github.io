import code
from xmlrpc.client import Boolean


print(type("asdf"))

pi = 3.14 # π的值
radius = 11 # 圆形的半径
area = pi * (radius ** 2) # 圆形的面积

if ( not True and True and True):
    print("asdff")
print("asdfdf")

print(3.+.5)

# name = input("Enter your name:")
# print("Are you really", name, "?")

# x = 3.2 plus 3.2


a = int(input("Enter a number:"))
b = int(input("Enter another number:"))
r = a % b
while r != 0:
    a,b = b,r
    r = a % b
print(b)

n = input("请输入:")
print(n * "ok")
