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
    def setBirthday(self, month, day, year):
        self.birthday = datetime.date(year, month, day)
    def getAge(self):
        if self.birthday == None:
            return None
        return int((datetime.date.today() - self.birthday).days / 365)
    def __lt__(self, other):
        if self.lastName == other.lastName:
            return self.name < other.name
        return self.lastName < other.lastName

class SJTUPerson(Person):
    nextIdNum = 0
    def __init__(self, name):
        Person.__init__(self, name)
        self.idNum = SJTUPerson.nextIdNum
        SJTUPerson.nextIdNum += 1
    def getIdNum(self):
        return self.idNum
    def __lt__(self, other):
        return self.idNum < other.idNum

p1 = SJTUPerson("San Zhang")
p2 = SJTUPerson("Si Li")
p3 = SJTUPerson("Wu Wang")
p4 = Person("Liu Ma")

print("p1 < p2 = " + str(p1 < p2))
# print('p3 < p2 = ' + str(p3 < p2))
# print('p4 < p1 = ' + str(p4 < p1))
