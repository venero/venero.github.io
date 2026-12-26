i = 1234
f = 3.14
s = "Hello"
l = [1,2,3,4]
d = {1:"one",2:"two"}

c_x, c_y = 3, 4
o_x, o_y = 0, 0
dist = ((c_x-o_x)**2 + (c_y-o_y)**2)**0.5
print(dist)

class Coordinate(object):
    """two-dimensional coordinate"""
    def __init__(self, x, y):
        self.x = x
        self.y = y

def null(other):
    return 

class Coordinate(object):
    a = 0
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def distance(self, other):
        print(self.a)
        x_diff_sq = (self.x - other.x)**2
        y_diff_sq = (self.y - other.y)**2
        return (x_diff_sq + y_diff_sq)**0.5

c = Coordinate(3,4)
o = Coordinate(0,0)

print("distance = "+str(c.distance(o)))
print("distance = "+str(Coordinate.distance(c,o)))

print(id(c.distance))
print(id(o.distance))
print(id(Coordinate.distance))
o.distance = null
print(id(c.distance))
print(id(o.distance))
print(id(Coordinate.distance))

class IntSet(object):
    def __init__(self): # 创建一个空的整数集合
        self.vals = []
    def insert(self, e): # 将e插入self
        if e not in self.vals:
            self.vals.append(e)
    def remove(self, e): # 从self中删除e
        self.vals.remove(e)
    def member(self, e): # 检查e是否在self中
        return e in self.vals
    def getMembers(self): # 返回self中元素的列表
        return self.vals[:]
    def __str__(self): # 返回表示self的字符串
        self.vals.sort()
        result = ''
        for e in self.vals:
            result = result + str(e) + ','
        return '{' + result[:-1] + '}'

import datetime

class Person(object):
    def __init__(self, name):
        # 创建一个人
        self.name = name
        self.birthday = None
        self.lastName = name.split(' ')[-1]

    def getLastName(self):
        # 返回self的姓
        return self.lastName

    def __str__(self):
        # 返回self的全名
        return self.name

    def setBirthday(self,month,day,year):
        # 将self的生日设置为输入的年月日
        self.birthday = datetime.date(year,month,day)

    def getAge(self):
        # 返回self的当前年龄
        if self.birthday == None:
            return None
        return (datetime.date.today() - self.birthday).days

    def __lt__(self, other):
        # 首先按照姓进行比较，如果姓相同，就按照全名比较
        if self.lastName == other.lastName:
            return self.name < other.name
        return self.lastName < other.lastName

import datetime

class Person(object):
    def __init__(self, name):
        self.name = name
        self.birthday = None
        self.lastName = name.split(' ')[-1]

    def getLastName(self):
        return self.lastName

    def __str__(self):
        return self.name

    def setBirthday(self,month,day,year):
        self.birthday = datetime.date(year,month,day)

    def getAge(self):
        if self.birthday == None:
            return None
        return int((datetime.date.today() - self.birthday).days/365)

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
print(str(p1) + '\'s id number is ' + str(p1.getIdNum()))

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

p5 = Grad('Qi Sun')
print(type(p5) == Grad)
print(type(p5) == Student)
print(isinstance(p5, Grad))
print(isinstance(p5, Student))

class Grades(object):
    def __init__(self):
        # 创建一个空的成绩册
        self.students = []
        self.grades = {}
        self.isSorted = True
    def addStudent(self, student):
        # 假设student为Student类型，将student添加到成绩册
        self.students.append(student)
        self.grades[student.getIdNum()] = []
        self.isSorted = False
    def addGrade(self, student, grade):
        # 假设grade为浮点数，将grade添加到student的成绩列表
        self.grades[student.getIdNum()].append(grade)
    def getGrades(self, student):
        # 返回student的成绩列表
        return self.grades[student.getIdNum()][:]
    def getStudents(self):
        # 返回成绩册中排好序的学生列表
        if not self.isSorted:
            self.students.sort()
            self.isSorted = True
        return self.students[:]#返回一个学生列表的副本
        
    def getStudents(self):
        # 按字母顺序每次返回成绩册中的一个学生
        if not self.isSorted:
            self.students.sort()
            self.isSorted = True
        for s in self.students:
            yield s

CS1001 = Grades()
...
for s in CS1001.getStudents():
    print(s)

for s in CS1001.getStudents():
    print(s)


list1 = [1,2,3,4]
print(list1[2,3])