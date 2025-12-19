#5)
'''first_name  = input("enter yout fist name:")
last_name = input("enter your second name:")
new = first_name + " " + last_name
print(new[::-1])'''

#6)
'''input_numbers = input("Enter the number with comma sepration : ")
new_value = input_numbers.split(",")
print(list(new_value))
print(tuple(new_value))'''

#7)
'''file_name = input("enter your file name with file extension:")
extension = file_name.split(".")
print(extension[1])'''

#8)
'''
color_list = ["Red","Green","White" ,"Black"]
print(color_list[0],color_list[-1])'''

#10)
'''n = int(input("enter a value"))
new = n + int(str(n)*2)  +int(str(n)*3)
print(new)'''

#11)
#print(sorted.__doc__)

#12)
'''
import calendar
new = calendar.month(2002,8)
print(new)'''

#13)
#'''
#here_document = '''
#a string that "don't" have to escape
#this 
#is a.....multi-line
#hero'''
#print(here_document)'''

#14)
'''
from datetime import date
a =date(2014, 7, 2)
b =date(2014, 7, 11)
c = b - a
print(c)'''

#15)
'''import math
volume_of_sphere =(4/3)*math.pi*pow(6,3)
print(volume_of_sphere)'''

#16)
'''a = int(input("enter a number:"))
result = abs(17 - a)
print(result)'''

#17)Number Range Tester - Dont Know

#18)Triple Sum Calculator
'''
def triple_sum_calculator(x,y,z):
    sum = x+y+z

    if x == y == z:
        return sum * 3
    else:
        return sum
result=triple_sum_calculator(12,12,12)
print(result)
'''

#19)Prefix "IS" String Modifier
'''
def Is_string(str):
    if str[:2] == "Is" and len(str) > 2:
        return str
    else:
        return "Is"+str
result=Is_string("Is_hello")
print(result)'
'''

#20)String Copy Generator 
def string_copy_generator(str):
    no_of_copies = int(input("no of copies:"))
    return str * no_of_copies
result = string_copy_generator(".text")
print(result)


