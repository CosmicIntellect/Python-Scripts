# Ask the user to enter a number as a string
num_str = input("Enter a number (as a string): ")

# Convert to integer
num_int = int(num_str)

# Convert to float
num_float = float(num_str)

# Convert to string again
num_string_again = str(num_float)   # or str(num_int)

# Print all values with their types
print("Integer value:", num_int, "Type:", type(num_int))
print("Float value:", num_float, "Type:", type(num_float))
print("String again:", num_string_again, "Type:", type(num_string_again))
""