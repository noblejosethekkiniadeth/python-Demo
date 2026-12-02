# Arithmatic operators are +,-,*,/,//,%,**
a,b,c=20,5,3
print(a+b)
print(a-b)
print(a*b)
print(a/b) # normal division(decimal values included )
print(a//b) # Floor division(decimal values not included )
print(a%b) # Modular division (division reminder)
print(a**c) # power value ( base ** exponent)

# Comparison Operators are >,<,<=,>=,==,!=
print(a>b)
print(a==b)
print(a!=b)

# Relational Operators are +=,-+,*= Etc
a,b,c=20,5,3
#a=a+b
a+=b # this is a = a+b
print(a)
a-=b # this is a = a-b
print(a)
a*=b # this is a = a*b
print(a)

# Logical Operators are and,or,not
# and for all condition should met
# or is for check minimum one condition
# not is for the oposite act
a,b,c=20,5,3
print(a>b and b<c and b==c)
print(a>b or b<c or b==c)
print(not a>b)

# Membership  - in,not in ( Presence check)
x=[1,2,3,True]
print(2 in x)
print(2 not in x)

x="Hello"
print("H" in x)

#Identity operators - Is and Is not
a,b = 10,"10"
print(a is not b)

