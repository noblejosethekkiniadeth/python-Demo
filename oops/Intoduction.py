# Object oriented programing is a programming paradigm or approch in which we orginase and maintain code using classws and objects
# insted of writing all codes as seperate functiopns we combaine related data and functions in a single unit called as class
# reseable, orgainse , maintainable, data baccess control, security and easy to extend and modify.
# Class - its blue print or templete used to create objects
# Object - is an instance of a class , which can make use of all data and functions decelered in the class
# Attribute : variable that represent the properties(raw data) of an object
# Methods : functions defined inside a class that represent the behaviour of an object

# in a car management system
# attributies -  Brand, Model, colour , fuel, capacity, speed
# Methodes : Start, Stop, Accelerate, Break Etc
# Class : car design\
# Object : Honda, Kia, Toyota
class CarDesign:
    Brand = "Toyota"
    Colour = "Black"
    def start(self): # # Self represents current object, using which the method is actually called
        print("Vechle started")

c1= CarDesign()
print(c1.Brand)

c2= CarDesign()
print(c2.Colour)
c2.fuel = "Petrol"
print(c2.fuel)
# Here the attribute fuel is accessable only through the object c2 even through its added to the class
c1.start()
c2.start()

# Self represents current object, using which the method is actually called
class CarDesign:
    def __init__(self, brand, colour, fuel,speed):
        self.brand = brand
        self.colour = colour
        self.fuel = fuel
        self.speed = speed
    def showDetails(self):
        print(f"{self.brand}-{self.colour}-{self.fuel}-{self.speed}")

C1 = CarDesign("Toyota","Black","Petrol","200")
C2 = CarDesign("Honda","White","Diesel","200")
C1.showDetails()


class Employee:
    def __init__(self,name,salary,ID):
        self.name=name#instance variables
        self.salary=salary
        self.ID=ID
    def showdetails(self):
        print(f"{self.name} - {self.salary} - {self.ID}")
    def greetings(self, reason="Bonus"):
        print(f"Welcome {self.name} for {reason}")
E1 = Employee("Pinku","50K", "123")
E2= Employee("Emil","60K", "111")
E3= Employee("Leo", "70K", "124")
E1.showdetails()
E2.showdetails()
E3.showdetails()
E1.greetings("Increment")
E2.greetings()
E3.greetings()

# There are four filters in Oops - Inheritance, Encapsulation, Polymorphism, Abstraction.

# Inheritance - Onc class can acquire the properties and menthods of another class

class Developer(Employee): #  Developer class is a child class of Employee
    def tasks(self ):
        print("Development")
Dev = Developer("jain",75000,"145")
Dev.showdetails()
Dev.greetings()
Dev.tasks()
# here there is only one parent class and one child class, thus a single inheritance is performed.\
# Multipe inheritance - more than 1 parent and single child class
'''class Parent1:
    skill = "Teaching"
class Parent2():
    interest = "swimming"
class Child (Parent1, Parent2):
    pass

Chi = Child()
print(Chi.interest)
print(Chi.skill)'''

# MultiLevel Inheritance

class Parent:
    skill = "Teaching"
class Intermediate(Parent):
    interest = "swimming"
class Child (Intermediate):
    pass

Chi = Child()
print(Chi.interest)
print(Chi.skill)

# Heierachial inheritance : multiple child classes inherit from the same parent class
# Hybrid inheritance : Customised inheritance where combination of 2 or more inheritance are utilized

# polymorphism - It allows the same method name to behave differently deponding on the object or data it works with
class Calculation:
    def result(self,a,b,):
        print(a+b)

class OutPut(Calculation):
    def result(self,a,b,):
        super().result(a,b) # This will execute the method result in the class parent class immediately
        print(a*b)

cal1 = Calculation()
#cal1.result(2,3)
cal2 = OutPut()
cal2.result(4,5)
# here method results is present in both classes and they perform
# diff tasks , but when the child class object invokes the method
# (result), it overrides

# Encapsulation
# it means wrapping data and methods together inside a single
# class and restricting direct access to the data
# Thus ultimatly data proaction and security is achived
# security can be ensured using access modifiers (public, protected, private)

class Student:
    def __init__(self):
        self.name = "Noble" # the variable is public, can be accessed and
                            # modified both inside and outside the class
s1= Student()
print(s1.name) # Accessed outside the class
s1.name = "Joseph" # Modified outside the class
print(s1.name)
 # Proctected Variable
class Teacher:
    def __init__(self):
        self._salary= "Teacher" # the variable salary is procted means
                                # it is inteted for internal use with in the class
                                # and its sub classes

Tec= Teacher()
print(Tec._salary)

# Private variables
# declered using double underscore (__) can not access the variable directly
# can be used only through a public method

class Employee:
    def __init__(self):
        self.__EmpId = 1235
    def getEmpId(self):
        print(self.__EmpId)
emp= Employee()
#print(emp.__EmpId) Can not be accessed dircetly
emp.getEmpId()
# real world example
# balence Enquiry deposit, withdrewl, inBank account
# can be performed by the autherizd custoner(Account holder)only
# here getEmpId methoed is getter method to fetch the private data

# Abstraction - It means hiding the internal implementation details
            # showing only the essential features to the user
# to achive abstraction in python we require
# Abstract class, Abstract Methods, abc module, ABC class and @abstractmethod decorator







