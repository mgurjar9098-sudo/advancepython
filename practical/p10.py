#  Write a Python program to print custom exceptions. 

# Custom Exception Class
class AgeError(Exception):
    pass

def check_age(age):
    if age < 18:
        raise AgeError("AGE IS NOT VALID")
    else:
        print("AGE IS VALID")

try:
    age = int(input("Enter age: "))
    check_age(age)

except AgeError as e:
    print("Custom Exception:", e)

except ValueError:
    print("Please enter a valid number!")
