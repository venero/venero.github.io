class Coordinate(object):
    def __init__(self, x, y):
        self.x = x
        self.y = y
    # def __str__(self):
    #     return "<"+str(self.x)+","+str(self.y)+">"

c = Coordinate(3,4)

print(c)

# print(type(c) == Coordinate)
# print(type(c) == object)

# print(isinstance(c, Coordinate))
# print(isinstance(c, object))