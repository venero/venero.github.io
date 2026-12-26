from binarytree import *

def DFSBinary(root, value):
    stack = [root]
    while len(stack) > 0:
        temp = stack.pop(0)
        # print('at node ' + str(temp.getValue()))
        if temp.getValue() == value:
            return temp
        else:
            if temp.getRightBranch():
                stack.insert(0, temp.getRightBranch())
            if temp.getLeftBranch():
                stack.insert(0, temp.getLeftBranch())
    return False

def TracePath(node):
    if not node.getParent():
        return [node]
    else:
        return TracePath(node.getParent()) + [node]

n = DFSBinary(n5, 6)
L = TracePath(n)
printlist(L)