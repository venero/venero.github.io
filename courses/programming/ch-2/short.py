# https://docs.python.org/zh-cn/3/reference/expressions.html#and
def test():
    print("test")
    return True
    # return False

print("-- Short-circuiting --")

print(test() and False)
# print(False and test())

# print(test() or True)
# print(True or test())

print("-- Integer --")

print(1 and 2 and 3)
print(1 and 0 and 3)
print(1 or 2 or 3)
if (1 and 0 and 3):
    print("in")

print("---------")