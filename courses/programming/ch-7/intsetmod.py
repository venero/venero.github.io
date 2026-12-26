class IntSet(object):
    def __init__(self):
        self.vals = []
    def insert(self, e):
        if e not in self.vals:
            self.vals.append(e)
    def member(self, e):
        return e in self.vals
    def remove(self, e):
        if e in self.vals:
            self.vals.remove(e)
    def getMembers(self):
        return self.vals[:]
    def __str__(self):
        self.vals.sort()
        result = ""
        for e in self.vals:
            result += str(e) + ","
        return "{" + result[:-1] + "}"
