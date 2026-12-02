# File handling -it is the operation performed to interact with external file in safe
# Files which we can handle - txt, json file, excel
# txt file
'''file = open("data.txt","r") # data.txt file is opened and read in the variable file in read mode

content = file.read()
print(content)
print(file)
file.close()

file = open("data.txt","r") # data.txt file is opened and read in the variable file in read mode

content = file.readlines()
print(content)
print(file)
file.close()

file = open("data.txt","r") # data.txt file is opened and read in the variable file in read mode

content = file.readline()
content1 = file.readline()
print(content,content1)
print(file)
file.close()

# in read mode 3 methods can be performed - read, readlines, readline
file1 = open("data.txt","w")
file1.write("Hello World") #  write method always over writes the contant
file1.close()

file2 = open("data.txt","w")
file2.write("Good morning")
file2.close()

# append mode
file3 = open("data.txt","a")
file3.write("\n Good afternoon")
file3.close()

# in both write and append mode works for existing as well as non exixting files
# create mode
file4 = open("data.txt","x")
file4.close()

## opening filee using with statement - it automatically closes as soon as execution finish.
with open("data.txt","r") as file:
    print(file.read())

# Json file Handling
import json
file5 = open("data.json","r")
content= json.load(file5)
print(content["name"])

# Open Pyxl - its a python liberary used to read write and modify excell files.
#
'''
import openpyxl
workBook = openpyxl.load_workbook("C:\\Users\\Mursal\\Downloads\\Book1.xlsx")
sheet = workBook["Sheet1"]
print(sheet.cell(row=2, column=1).value) # first method
print(sheet["A2"].value) # Second method

# Excel sheet iteration
# row iteration
for row in sheet.iter_rows():
    for cell in row:
        print(cell.value)

for row in sheet.iter_rows(values_only=True):
    print(row)

for row in sheet.iter_rows(min_row=2,max_row=3, min_col=1, max_col=2):
    for cell in row:
        print(cell.value)

'''workBook2 = openpyxl.Workbook()
sheet2 = workBook2.active
sheet2.title = "stud1"
workBook2.save("C:\\Users\\Mursal\\Downloads\\students.xlsx")'''





