num1 = float (input("Enter First Number: "))
num2 = float (input("Enter Second Number: "))

sum_result = num1 + num2
diffrence = num1 - num2 
product = num1 * num2 

if num2 !=0:
  quotient = num1 / num2
else:
  quotient = "unidentified (cannot divide by zero)"

print ("Sum:",sum_result)
print ("Diffrence:", diffrence)
print ("Product: ", product)
print ("Quotient: ", quotient)

