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

class Grades(object):
    def __init__(self):
        self.students = []
        self.grades = {}
        self.isSorted = True
    def addStudent(self, student):
        self.students.append(student)
        self.grades[student.getIdNum()] = []
        self.isSorted = False
    def addGrade(self, student, grade):
        self.grades[student.getIdNum()].append(grade)
    def getGrades(self, student):
        return self.grades[student.getIdNum()][:]
    def getStudents(self):
        if not self.isSorted:
            self.students.sort()
            self.isSorted = True
        return self.students[:]

def gradeReport(course):
    for s in course.getStudents():
        tot = 0.0
        numGrades = 0
        for g in course.getGrades(s):
            tot += g
            numGrades += 1
        if numGrades == 0:
            print(str(s) + " has no grades")
        else:
            average = tot / numGrades
            print(str(s) + "'s mean grade is " + str(average))            

ug1 = UG("San Zhang", 2023)
ug2 = UG("Si Li", 2024)
ug3 = UG("Wu Wang", 2025)
g1 = Grad("Liu Ma")
g2 = Grad("Qi Sun")
CS1001 = Grades()
CS1001.addStudent(ug1)
CS1001.addStudent(ug2)
CS1001.addStudent(ug3)
CS1001.addStudent(g1)
CS1001.addStudent(g2)
# Lab 1
CS1001.addGrade(ug1, 90)
CS1001.addGrade(ug2, 100)
CS1001.addGrade(g1, 90)
CS1001.addGrade(g2, 90)
# Lab 2
CS1001.addGrade(ug1, 90)
CS1001.addGrade(ug2, 100)
CS1001.addGrade(g1, 90)
CS1001.addGrade(g2, 100)

gradeReport(CS1001)
for i in range(len(CS1001.getStudents())):
    print("["+str(i)+"] "+str(CS1001.getStudents()[i]))
    
for i in range(len(CS1001.students)):
    print("["+str(i)+"] "+str(CS1001.students[i]))
