# functionsPackage are block of reuseable code that perform a specific tasks
# it helps to organize programs in to smaller manageable pieces - it prevents code redendancy
#def function_name(parameters):
    #block of code
 #   pass
#function_name()# calling or invocation of function
# non parameterized function
'''def greeting():
    print("Hello")


greeting()
greeting()
greeting()

# parameterized function
def greet(name,age):
    print("Hello"+" "+name,age)

greet("Noble",12) # Argument is passed through invocation & received through parameters
greet("Joseph", 20) # Output Hello Josep


#Default parameters
def student(name,age, class_name="Grade 4", school="abc"):
    print("Hello"+" "+name,age,class_name,school)
student("Pinku", 8)
student("Emil", 10, "Grade 5")

# Return statements
def addition (a,b):
    c=a+b
    return c
#print(addition(5,6))
output = addition(5,6)
print(output)

# Arbitrary arguments (* args)
def surveyResults (*data):
    print(data)
surveyResults("Noble",30)
surveyResults("Joseph",5,"Thrissur")

# Arbitrary Keyword Arguments (** Kwargs)
def surveyResults (**data):
    print(data["UserName"])
surveyResults(UserName="Noble123",Password="Welcome@123")
surveyResults(Name="Joseph",Location="IJK")'''

# Anonymous functionsPackage # Lambda functionsPackage
total = lambda a,b: a+b
#syntax = lamda parameters: Expression
(total(10,20))
x=total(50,40)
print(x)

# using a lamda function find the cube of any numbers
cube = lambda a:(a**3,a**2) #
print(cube(5))
# no need of Def keyword, function name, explicit return statement
result = lambda a:(a**3,a**2)
cube,squre=result(5)
print(cube)
print(squre)

def multiply(a,b):
    print(a*b)
    if __name__ == "__main__":
         print(multiply(2,3))







