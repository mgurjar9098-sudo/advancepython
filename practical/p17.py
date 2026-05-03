# 17) Write a Python program to show hybrid inheritance. 


# Base class
class A:
    def show_A(self):
        print("This is class A")

# Derived from A
class B(A):
    def show_B(self):
        print("This is class B")

# Another base class
class C:
    def show_C(self):
        print("This is class C")

# Derived from both B and C (Hybrid inheritance)
class D(B, C):
    def show_D(self):
        print("This is class D")

# Creating object
obj = D()

# Calling methods from all classes
obj.show_A()  # from A
obj.show_B()  # from B
obj.show_C()  # from C
obj.show_D()  # from D