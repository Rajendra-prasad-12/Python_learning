#Day-2 : 30-days of python programming

import math

firstname = "rajendra Prasad"
last_name = "V"
full_name = "Rajendra Prasad"
country = "India"
city = "Chennai"
age = 23
year = 2025
is_married = "No"
is_true = True
is_light_on = False
working_at, aiming_to = "Airview Robotics" , "Google"


print(type(firstname))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))
print(type(working_at))

print(len(firstname))
print(len(firstname) == len(last_name))

num_one = 5
num_two = 4

total = num_one + num_two
print(total)

diff = num_two - num_one
print(diff)

product = num_one * num_two
print(product)

division = num_two / num_one
print(division)

variable_remainder = num_two // num_one
print(variable_remainder)

#area of a circle
radius = int(input("Enter the radius of the circle : "))
area_of_circle = math.pi * ((radius)**2)
circum_of_circle = 2 * math.pi * radius

print(area_of_circle)
print(circum_of_circle)



