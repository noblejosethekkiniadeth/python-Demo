# While loop in python repeatedly executes a block of codes as long as the specified condition remains True
# ITERATE FIRST 10 NATURAL NUMBERS
'''x=1
while x<=10:
    print(x)
    #x=x+1
    x+=1

for i in range(1,11,1):
    print(i)
# ITERATE FIRST 10 NATURAL NUMBERS & print all even numbers
x=1
while x<=10:
    if x%2==0:
        print(x)

    x+=1

# ask the user to enter the password untill they type "Admin"
#Once thet get it right Print welcom and stop the program
while True:
    password=input("Enter your password: ")
    if password=="Admin":
        print("Welcome Admin")
        break
    else:
        print("Password not matched, try again")'''

# iterate the first 10 natural numbers in reverse order
x=10
while x>=1:
   print(x)
   x-=1

# Method 2 -
x=10
while x<=1:
   pass
