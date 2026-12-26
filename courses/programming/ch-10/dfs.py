from binarytree import *

def DFSBinary(root, value):
    stack = [root]
    while len(stack) > 0:
        temp = stack.pop(0)
        print('at node ' + str(temp.getValue()))
        if temp.getValue() == value:
            return True
        else:
            if temp.getRightBranch():
                stack.insert(0, temp.getRightBranch())
            if temp.getLeftBranch():
                stack.insert(0, temp.getLeftBranch())
    return False

print(DFSBinary(n5, 6))
# print(DFSBinary(n5, 10))