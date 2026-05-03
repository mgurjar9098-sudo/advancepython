# 13) Write a Python program to show single inheritance.

class Father:

    def father_class(self):
        print("father class")

class child(Father):

    def child_class(self):
        print("child class")


c=child()
c.father_class()
c.child_class()


