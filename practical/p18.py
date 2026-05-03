
# using method 
class A:

    def show(self):
        print("this is A class")

class B(A):

    def show1(self):
        super().show()
        print("this is B class")


obj=B()
obj.show1()


# using constructor

class A:
    def __init__(self,name):
        self.name=name



class B(A):

    def __init__(self,name,age):
        super().__init__(name)
        self.age=age


    def show1(self):
        print(self.name)
        print(self.age)
       


obj=B("ram",22)
obj.show1()

