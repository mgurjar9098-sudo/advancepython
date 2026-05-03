#  14) Write a Python program to show multilevel inheritance.

class grandfather:

    def grand_display(self):
        print("it is grand father class")

class father(grandfather):

    def father_display(self):
        print("it is father class")


class son(father):

    def son_display(self):
        print("it is son class")

obj=son()
obj.grand_display()
obj.father_display()
obj.son_display()