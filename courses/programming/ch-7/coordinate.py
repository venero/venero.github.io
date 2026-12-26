import class2 as cd

a = cd.Coordinate(0, 3)
b = cd.Coordinate(4, 0)
print("a->b distance = " + str(a.distance(b)))
print("a->o distance = " + str(a.distance(cd.o)))
# print("a->c distance = " + str(a.distance(cd.c)))