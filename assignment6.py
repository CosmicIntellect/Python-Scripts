# Ask the user to enter the temperature in Celsius (as a string)
celsius_str = input("Enter temperature in Celsius: ")

#Convert thr string in float
celsius_temp = float(celsius_str)

# Apply the conversion formula
# FahrenheitTemp = (CelsiusTemp * (9/5)) + 32
FahrenheitTemp = (celsius_temp * (9/5)) + 32

#Print the result
print("Tempretaure in FahrenheitTemp is = ", FahrenheitTemp)