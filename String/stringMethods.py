x="He*llo 12*3"
# String are immutable, means once the String is created, we cannot modify its individual charactors directly
x.lower()
print(x)
print(x.lower())
print(x.isupper()) # Checks only the charactors in the String, dosent look for the numbers
print(x.swapcase()) #
print(x.split()) # split seperates the elements at white space by default
print(x.split("*"))
print(x.count("l"))
print(x.replace("l","#")) # all l is replaced by #
print(x.replace("l","#",1)) #  1st l is replaced by #
print(x.index("e"))
print(x.isdigit()) # check if String is completely consist of digits
