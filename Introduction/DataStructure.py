#Data structure - used to store multiple data st a time
# List, Tuple, Set, Dictionary
# Mutable Data types - Set, List, Dictionary
# Immutable Data Types - Tuple, Int, String, Boolean , float
    # List - Mutable, Ordered, Indexing, Slicing, Duplicates allowed

x=[10,1.2,True,"Noble","Noble",[100,200]]
print(x)
print(type(x))
print(x[0])
print(x[2])
print(x[-1])
y=x[1:4] # 1:4 provided values in position 1,2,3 and Outer limit (or 4 th position) gets excluded
print(y)
print(len(x)) # To get the length of the list
x.append(False)
print(x)
x.append("Joseph")
print(x)
print(x.count("Noble")) # To Get the count of the element in the list
print(x.index("Noble")) # To Get the first index position of the element in the list
x.remove(True) # To removes the first occourance in the list
print(x)
print(x.append(200))# return none
print(x)
# how to input a String from a user
Name=input("Enter your first name :")
LastName=input("Enter your last name :")
Location=input("Enter your location:")
print(f"I am {Name} {LastName} from {Location}") # f" - format String
print ("I am" +Name+LastName+" i am from "+Location)

# how to input an integer from user
#Age=int(input("Enter your age :"))
#Height =int(input("Enter your height :"))
#print(Age,Height)
Myage=25
Age=str(Myage)
print(type(Age))

#Tuple
Student= (10,True,18.5,"Hello",[1,2,3],(4,5,6),True) # Decelares with the circular bracket and for the list Decelares with squre brackets
print(Student)
print(type(Student))
print(Student[0])
print(Student.count("Hello"))
print(Student.index(True))
Student=list(Student) # Chaangeing to list to update the tuple and we can recovert , thosee are in below steps
Student.append("Temp")
print(Student)
Student=tuple(Student)
print(Student)

Fruits= ("apple","banana","mango","grapes", "pineapple")
a,b,*c= Fruits
print(a,*b)
print(a)
print(b)
print(c)
print(Fruits)


#Dictionary : Named index data type in python
Teacher={"name":"Bobby","Age": 34,"IsTeacher":True}
print(Teacher)
print(type(Teacher))
print(Teacher["Age"])
Teacher["Subject"] = "Python" # To add to the dictionary
print(Teacher)
Teacher.pop["Age"] # To remove
print(Teacher)
x=Teacher.get("Age")
print(x)
print(Teacher.keys())# returns as list
print(Teacher.values())#  returns as list
print(Teacher.items())#  returns as tuple of items  inside a list

#Set
x={1}
print(type(x))
y=set()
print(type(y))
#inordewr to create an empty list set, the preferred methoed is set
# incase of providing {}, atleast one value should be provided

x= {1,2,5.5,True,"Hello","Hello"}
print(x)
print(type(x))


