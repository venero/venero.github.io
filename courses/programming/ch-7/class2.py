class Coordinate(object):
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def distance(self, other):
        x_diff_sq = (self.x - other.x) ** 2
        y_diff_sq = (self.y - other.y) ** 2
        return (x_diff_sq + y_diff_sq) ** 0.5

o = Coordinate(0, 0)

if __name__ == "__main__":
    c = Coordinate(3, 4)
    print("c->o distance = " + str(c.distance(o)))
    print("o->c distance = " + str(o.distance(c)))
