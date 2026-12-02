# there ate two control flow statements(looping statements) in python : for and while
# they are used to execute a block of code repeatdely
# for loop - used to iterate over a sequence of iterables (string, list, tuple, dictionary)
# used if the number of iterations are known
# iteration in a list
x=[1,2,3,4,5,11]
'''for item in iterable
    block of code'''
for i in x:
    print(i) # in case of for loop, number o iteration is equal to the length of iterable
# iterate the list and print only even numbers
for i in x:
    if i%2=="0":
        print(i)

# iterate the list and print odd even numbers
odd= []
even= []
for i in x:
    if i%2!="0":
        odd.append(i)
    else:
        even.append(i)

        print(odd)
        print(even)


# iteration of range of numbers
# iterate first 18 natural numbers 1,2,..10
for i in range(10): # incase of single number always start at 0 AND last number get excluded.
   print(i)
for i in range(1,11,1): # Starting value, ending value+1, step
    print(i)

# iterate first 18 natural numbers and get all odd numbers
for i in range(1,21,2):
    print(i)
    #print(i, end=" ") ## to print everything in one line

x="Hello dear python"
# expected output iterate words one by one
for word in x.split():
    print(word)

# Write a python program to find the sum of first 10 natural numbers, exp output is 55
sum = 0
for i in range (1,11):
    sum = sum + i
    print(sum)

# Write a python program to find the factorial of a number, input is 5 and output is 128

num= 5
factorial = 1

for i in range(1,num+1):
    factorial = factorial*i
    print(factorial)


