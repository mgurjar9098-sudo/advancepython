# Write a Python program to handle multiple exceptions (e.g., file not found, division by zero). 


try:
    # Taking filename input
    filename = input("Enter file name to open: ")
    
    # Trying to open file
    file = open(filename, "r")
    content = file.read()
    print("File content:\n", content)
    file.close()

    # Taking numbers for division
    num1 = float(input("Enter numerator: "))
    num2 = float(input("Enter denominator: "))

    # Division operation
    result = num1 / num2
    print("Division result:", result)

except FileNotFoundError:
    print("Error: File not found! Please check the file name.")

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

except ValueError:
    print("Error: Invalid input! Please enter numeric values.")

except Exception as e:
    print("Unexpected error occurred:", e)