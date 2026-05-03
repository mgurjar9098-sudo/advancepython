#  7) Write a Python program to handle exceptions in a calculator. 

# Write a Python program to handle exceptions in a simple calculator (division by zero, invalid 
# input). 

try:
    num1=int(input("enter the first number "))
    num2=int(input("enter the second number"))

    print("Choose operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    choice = input("Enter choice (1/2/3/4): ")

    if choice == "1":
        print("Result:", num1 + num2)

    elif choice == "2":
        print("Result:", num1 - num2)

    elif choice == "3":
        print("Result:", num1 * num2)

    elif choice == "4":
        try:
            result = num1 / num2
            print("Result:", result)
        except ZeroDivisionError:
            print("Error: Cannot divide by zero!")

    else:
        print("invalid input")
    
except ValueError as v:
    print("Error: Please enter valid numeric input!")
    