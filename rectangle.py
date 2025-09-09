#!/usr/bin/env python3

# display a welcome message
print("The Area and Perimeter program")
print()

# get input from the user
length = float(input("Please enter the length:\t\t"))
width = float(input("Please enter the width:\t\t\t"))

# calculate the area and perimeter
area = round(length * width, 0)
perimeter = round((length * 2) + (width * 2), 0)
            
# format and display the result
print()
print("Area:\t\t\t" + str(area))
print("Perimeter:\t\t" + str(perimeter))
print()
print("Bye!")


