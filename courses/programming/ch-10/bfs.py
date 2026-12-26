from binarytree import *

def BFSBinary(root, value):
    queue = [root]
    while len(queue) > 0:        
        temp = queue.pop(0)
        print('at node ' + str(temp.getValue()))
        if temp.getValue() == value:
            return True
        else:
            if temp.getLeftBranch():
                queue.append(temp.getLeftBranch())
            if temp.getRightBranch():
                queue.append(temp.getRightBranch())
    return False

print(BFSBinary(n5, 6))
# print(BFSBinary(n5, 10))