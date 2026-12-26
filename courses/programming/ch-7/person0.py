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

p1 = Person("San Zhang")
p1.setBirthday(2005, 1, 18)
print(p1)
# print(p1.getAge())
# print(p1.getLastName())
# print(p1.lastName)
