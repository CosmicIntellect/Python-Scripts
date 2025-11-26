# Ask the user to enter the radius (as input)
r = input("Enter the radius : ")

# Convert input to float because radius can be decimal
r = float(r)

#Formula for area os a circle : π * r * r
# Given π = 3.14
pi = 3.14
area = pi * r * r

#print the area
print("The area of the circle is =", area)