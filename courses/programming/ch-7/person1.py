import datetime

class Person(object):
    def __init__(self, name):
        self.name = name
        self.birthday = None
        self.lastName = name.split(" ")[-1]
    def getLastName(self):
        return self.lastName
    def __str__(self):
        return self.name
    def setBirthday(self, year, month, day):
        self.birthday = datetime.date(year, month, day)
    def getAge(self):
        if self.birthday == None:
            return None
        return int((datetime.date.today()-self.birthday).days/365)
    def __lt__(self, other):
        if self.lastName == other.lastName:
            return self.name < other.name
        return self.lastName < other.lastName

p1 = Person("San Zhang")
p2 = Person("Si Li")
p3 = Person("Wu Wang")

print(p1 < p2)

plist = [p1, p2, p3]
for i in range(len(plist)):
    print("[" + str(i) + "] " + str(plist[i]))

plist.sort()
for i in range(len(plist)):
    print("[" + str(i) + "] " + str(plist[i]))
