# Expression: x = 10 + 3 * 2 ** 2
# Python follows operator precedence (PEMDAS/BODMAS):
# 1. Exponents (**)
# 2. Multiplication and Division (* /)
# 3. Addition and Subtraction (+ -)

# Step 1: Exponent is solved first: 2 ** 2 = 4
# Step 2: Multiplication next: 3 * 4 = 12
# Step 3: Addition last: 10 + 12 = 22

x = 10 + 3 * 2 ** 2

# Print the result
print("The value of x is:", x)
