# Ask the user to enter a decimal number
num_str = input("Enter a decimal number (e.g., 45.78): ")

# Convert the input to float
num = float(num_str)

# Get the integer part using int()
integer_part = int(num)

# Get the fractional part by subtracting the integer part from the number
fractional_part = num - integer_part

# Print results
print("Integer part:", integer_part)
print("Fractional part:", fractional_part)
