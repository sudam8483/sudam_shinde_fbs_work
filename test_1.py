#Write a program to find the area and perimeter of following figure (Accept the
#length, breadth and radius from user:

import math

length = float(input("Enter length: "))
breadth = float(input("Enter breadth: "))
radius = float(input("Enter radius: "))

area = (length * breadth) + (math.pi * radius ** 2) / 2
perimeter = length + breadth + (breadth - 2 * radius) + (math.pi * radius)
print("Area =", area)
print("Perimeter =", perimeter)

#Write a program to calculate simple interest based on Principal, Rate and Time 
#(SI = P*R*T/100)

P = float(input("Enter Principal: "))
R = float(input("Enter Rate: "))
T = float(input("Enter Time: "))

SI = (P * R * T) / 100

print("Simple Interest =", SI)

#Write a program to accept distance in km and convert it into meters and
#centimeters both 

km = float(input("Enter distance in kilometers: "))

meters = km * 1000
centimeters = km * 100000

print("Distance in meters =", meters)
print("Distance in centimeters =", centimeters)