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

class Student(SJTUPerson):
    pass

class UG(Student):
    def __init__(self, name, classYear):
        SJTUPerson.__init__(self, name)
        self.year = classYear
    def getClass(self):
        return self.year

class Grad(Student):
    pass

p3 = SJTUPerson("Wu Wang")
p4 = Person("Liu Ma")
p5 = Grad("Qi Sun")
p6 = UG("Ba Zhou", 2024)
plist = [p3, p4, p5, p6]
for p in plist:
    print(str(p)+" is a student is "+str(isinstance(p, Student)))
    # print(str(p)+' is a student is '+str(type(p) == Student))
