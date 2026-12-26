from intsetmod import *

s = IntSet()
s.insert(3)
print(s.member(3))
print(s.member(4))
s.insert(3)
s.insert(5)
s.insert(4)
s.remove(3)
print(s)
