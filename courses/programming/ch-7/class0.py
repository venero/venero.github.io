class Coordinate(object):
    def __init__(self, x, y):
        self.x = x
        self.y = y

o = Coordinate(0, 0)
c = Coordinate(3, 4)

print("c.x = " + str(c.x))
print("o.y = " + str(o.y))
