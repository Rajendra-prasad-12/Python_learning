#Day -03
import math


age = int(23)
height = float(173.2)
my_mind = complex(2+3j)

#area_of_triangle
base = int(input("enter your base value:"))
height_t = int(input("enter your height of the triangle : "))
area_of_the_triangle = 0.5 * base * height_t 
print(area_of_the_triangle)

#perimeter
side_a = int(input("enter side a:"))
side_b = int(input("enter side b:"))
side_c = int(input("enter side c:"))
perimter = side_a + side_b+side_c
print(perimter)

#area and perimeter of a rectangle
lenght = int(input("enter lenght:"))
width  = int(input("enter width:"))
area_of_the_rectangle = lenght * width
perimter_of_rectangle = 2 *(lenght + width)

print(area_of_the_rectangle)
print(perimter_of_rectangle)


#area and circumference of a circle 
radius = int(input("enter radius:"))
area_of_the_circle = math.pi * (radius **2)
circumference_of_the_circle = 2 * math.pi * radius
print(area_of_the_circle)
print(circumference_of_the_circle)

#slope and euclidean_distance 
x1,y1 = 2,2
x2,y2 = 6,10
slope = (y2-y1) / (x2-x1)
euclidean_distance = math.sqrt((x2 - x1)**2+(y2-y1)**2)
print(slope)
print(euclidean_distance)

