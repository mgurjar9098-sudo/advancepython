# 19) Write a Python program to show method overloading. 


class Demo:
    def add(self, a, b=0, c=0):
        print("Sum =", a + b + c)

# Creating object
obj = Demo()

obj.add(10)        # 1 parameter
obj.add(10, 20)    # 2 parameters
obj.add(10, 20, 30) # 3 parameters