from binarytree import *

def DFSBinaryOrdered(root, value):
    stack = [root]
    while len(stack) > 0:
        temp = stack.pop(0)
        print('at node ' + str(temp.getValue()))
        if temp.getValue() == value:
            return True
        elif temp.getValue() > value:
            if temp.getLeftBranch():
                stack.insert(0, temp.getLeftBranch())
        else:
            if temp.getRightBranch():
                stack.insert(0, temp.getRightBranch())
    return False

print(DFSBinaryOrdered(n5, 6))
# print(DFSBinaryOrdered(n5, 10))