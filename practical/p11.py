# 11) Write a Python program to create a class and access the properties 
# of the class using an object. 

class student:
    name="ram"

    def show(self):
        print("name is",self.name)


s1=student()
print(s1.name) 
s1.show()