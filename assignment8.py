# Ask the user for Principal (P), Rate (R), and Time (T)
P = input("Enter the Principle amount (P) : ")
R = input("Enter the Rate of Interest (R) : ")
T = input("Enter the Time period in years (T) : ")

# Convert all inputs to float
P = float(P)
T = float(T)
R = float(R)


# Formula for Simple Interest:
# SI = (P * R * T) / 100
SI = (P * R * T) / 100

# Print the simple interest
print("The Simple Interest is = ", SI)