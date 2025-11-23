
# Get two numbers from the user
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Print the values before the swap
print(f"Before the swap:\nnum1 = {num1}\nnum2 = {num2}")

# Swap the values of num1 and num2
num1, num2 = num2, num1

# Print the values after the swap
print(f"After the swap:\nnum1 = {num1}\nnum2 = {num2}")
