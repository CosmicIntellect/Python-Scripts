#ask the user for two inrtegers and one float
int1 = int (input("Enter first number: "))
int2 = int (input("Enter second number: "))
flt = float (input("Enter third number: "))

#convert all integer to float
num1 = float(int1)
num2 = float(int2)
num3 = float(flt)

#calculate the average
average = (int1+int2+flt) / 3

#print the average
print("Avarage for all numbers : ", average)

