# Ask the user to enter two numbers
num1 = input("Enter thge first number: ")
num2 = input("Enter thge second number: ")

# Print the original values
print("Before swapping:")
print("num1 : ", num1)
print("num2 : ", num2)

# Swap the values using a temporary variable
temp = num1
num1 = num2
num2 = temp

# Print the values after swapping
print("After swapping :")
print("num1 = ", num1)
print("num2 = ", num2)