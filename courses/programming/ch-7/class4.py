class Coordinate(object):
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __sub__(self, other):
        x_diff = self.x - other.x
        y_diff = self.y - other.y
        return Coordinate(x_diff, y_diff)
    def __str__(self):
        return "<" + str(self.x) + "," + str(self.y) + ">"

a = Coordinate(5, 6)
b = Coordinate(1, 2)

print("a - b = " + str(a - b))
print("a - b = " + str(a.__sub__(b)))
print("a - b = " + str(Coordinate.__sub__(a, b)))
