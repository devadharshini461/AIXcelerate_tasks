# file=open("students.txt","r")
# for line in file:
#     data=(line.strip()).split("|")
#     print(data[1])

##Basic class and objects
class student():
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
    def total(self):
        return sum(self.marks)
    def ave(self):
        return round(self.total()/len(self.marks),2)
    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("marks:",self.marks)
        print("Total:",self.total())
        print("Average:",self.ave())

s1=student("Arun",18,[89,63,89])
s1.display()

##Class and Instance Variables
class Student():
    college="Bit"
    count=0
    def __init__(self,name):
        self.name=name
        Student.count+=1
    def display(self):
        return self.name

s3=Student("Arun")
s4=Student("Priya")
print("Total Students:",Student.count)

##Encapsulation-Private
class Marks():
    def __init__(self,name,marks):
        self.name=name
        self.__marks=marks
    def update(self,mark):
        if mark>0 and mark<100:
            self.__marks=mark
        else:
            return "Invalid Marks"
    def get(self):
        return self.__marks
    def display(self):
        print("Name:",self.name)
        print("Marks:",self.__marks)
a=Marks("Arun",65)
a.display()
a.update(95)
a.display()
print(a.name)
print(a.marks)