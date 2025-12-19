#Day 09 
'''
Conditionals
By default, statements in Python script are executed sequentially
 from top to bottom. 
 If the processing logic require so, 
 the sequential flow of execution can be altered in two way:'''

#Exercises 
age = int(input("Enter your Age:"))

if age >= 18:
    print("You are old enough to drive")
else:
    sub = 18 - age
    print(f"You need {sub} more years to learn to drive")

age_2 = int(input("Enter your Age:"))

if age_2 >=30:
    diff = age_2 - 30
    if diff <= 1:
        print(f"You are {diff} year older than me.")
    else:
        print(f"you are {diff} years older than me.")
else:
    print("you are younger than me.")


#exercises 02

grade = int(input("Enter your grade (in number): "))

if 80 <= grade <= 100:
    print("A")
elif 70 <= grade <= 79:
    print("B")
elif 60 <= grade <= 69:
    print("C")
elif 50 <= grade <= 59:
    print("D")
else:
    print("F")

Season = input("enter the month:").strip().capitalize()
Autumn = ["September", "October" , "November"]
Winter = ["December", "Jan" , "Feb"]
Spring = ["MArch", "April" , "May"]
Summer = ["June", "aug" , "July"]
if Season in Autumn:
    print("Autum")
elif Season in Winter:
    print("Winter")
elif Season in Spring:
    print("Spring")
elif Season in Summer:
    print("Summer")
