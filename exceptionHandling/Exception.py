# print (x) -  name error ( x is not defined)

# Value error because in put value is not intiger
#age  = int(input("Enter your age: "))
#print(age)

# file not found error
#file  = open("data.txt","r")
#file.close()

#  Syntex error
'''def show()
    print("Hello World")'''

# Exception - is an error that occour at run time,
# if not handled will interupet the over all program excution
# exception can be handled using 5 key words  - try, except, else, finally, raise.
# try -  contains code that might produce the exception
# except -  handles the exception
# Else - excutes if no exception occurs
# finally - Executes whether an exception occours opr not
# Raise - to Manually provide custon exception

try:
    age  = int(input("Enter your age: "))
    if age < 18:
        raise Exception("Your age is too young")
except ValueError:
    print("Please enter an integer")
except Exception as e:
    print("error",e)
else:
    print("Age is", age)
finally:
    print("End of program")

