          #Multi-Function Calculator

#collect two numbers from the user
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Choose an operation
print("\nChoose an operation:")
print("+ for Addition")
print("- for Subtraction")
print("* for Multiplication")
print("/ for Division")
print("// for Floor Division")
print("% for Modulus")

operation = input("Choose operation of your choice: ")

#Perform calculation
if operation == "+":
    results = round(num1 + num2, 2)
    print(f"Addition of:{num1} + {num2} = {results} ")

elif operation == "-":
    results = round(num1 - num2 , 2)
    print(f"Subtraction of: {num1} - {num2} = {results}")

elif operation == "*":
    results = round(num1 * num2 , 2)
    print(f"Multiplication of: {num1} * {num2} = {results}")

elif operation == "/":
    if num2 != 0:
        results = round(num1 / num2 , 2)
        print(f"Division of: {num1} / {num2} = {results}")
    else:
        print("Error: Cannot divide by zero.")
                    

elif operation == "//":
    if num2 != 0:
        results = round(num1 // num2 , 2)
        print(f"Floor Divison of: {num1} // {num2} = {results}")
    else:
        print("Error: Cannot divide by zero.")

elif operation == "%":
    if num2 !=0 :
        results = round(num1 % num2 , 2)
        print(f"Subtraction of: {num1} % {num2} = {results}")
    else:
        print("Error: Cannot divide by zero.")
else:
    print("Invalid operation. Please choose +, -, *, /, //, or %.")









