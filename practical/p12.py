#  12) Write a Python program to demonstrate the use of local and 
# global variables in a class.


# Global variable
x = 10  

class Demo:
    def show(self):
        # Local variable
        y = 5  
        print("Local variable y =", y)
        
        # Accessing global variable
        print("Global variable x =", x)

    def modify_global(self):
        global x
        x = x + 20
        print("Modified global variable x =", x)

# Creating object
obj = Demo()

# Calling methods
obj.show()
obj.modify_global()

# Checking updated global variable
print("Outside class, global x =", x)