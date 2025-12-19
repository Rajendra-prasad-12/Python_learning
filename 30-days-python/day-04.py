#day-04 string

#String = sequence of characters enclosed in quotes
#A string in Python is an immutable sequence of characters used to store text.

print("thirty " + "Days " + "of " + "Python")

company = "Coding For All"
fruit = "Banana Banana"
print(company)

print(len(company))

print(company.upper())
print(company.lower())

print(company.capitalize())
print(company.title())
print(company.swapcase())

print(company[:6])
print(company.find("For"))
print(company.rfind("ing"))
print(fruit.rfind("an"))
print(fruit.find("an"))

print(company.replace("Coding","Python"))
print(company.split())

string = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
print(string.split(","))

print(company[0])
print(company[-1])
print(company[10])

acronyms = "".join(x[0].upper() for x in company.split())
print(acronyms)

coding = "Python For All"

ac = "".join(y[0].upper() for y in coding.split())
print(ac)

print(company.index("C"))
print(company.index("F"))
print(company.rfind("l"))

sen = "You cannot end a sentence with because because because is a conjunction"
print(sen.rfind("b"))

print(sen.index("b"))
print(sen.rindex("e"))

print(sen[31:55])

print(company.startswith("Coding"))
print(company.endswith("Coding"))

new = '   Coding For All      '
print(new.strip())

py_lib = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
result = "# ".join(py_lib)
print(result)

print("Name \tAge \tCountry \tCity")
print("Asabeneh \t250 \tFinland \tHelsinki")

radius = 10 
area = 3.14 * radius ** 2
print(f"The area of a circle with radius 10 is {area} meters square")
