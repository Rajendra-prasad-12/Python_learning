#Day - 08 
#Dictinaries

#A dictionary is a collection of unordered, 
# modifiable(mutable) paired (key: value) data type.

#creating a dict
empty_dict = {}

person = {
    'first_name':'Rajendra Prasad',
    'last_name':'V',
    'age':23,
    'country':'India',
    'is_marred':False,
    'skills':['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address':{
        'street':'Space street',
        'zipcode':'02210'
    }
    }

print(len(person))
#Accessing dict
print(person['address'])

#get method - used to check and return keys if not found will not throw error unlike regular accessing

print(person.get("kumar"))

person["is_learing"] = "Python"
print(person.get("is_learing"))

print(person.keys())
lst = person.items()


#print(person.items())

print("('first_name', 'Rajendra Prasad')" in lst)

#exerises day 08

dog = {}

dog["Name"] = "tommy"
dog["colour"] = "beige"
dog["Breed"] = "nattu naai"
dog["legs"] = "4"
dog["age"] = "09"

print(dog)

student = {
    "first_name" : "kokki kumar",
    "last_name" : "D",
    "Gender" : "Male",
    "Age" : 45,
    "Skills" : "Python, Html"
}

print(len(student))

print(student["Skills"])

student["Skills"] = "Python,Html ,Java"
print(student)

print(student.keys())
print(student.values())

print(student.items())


