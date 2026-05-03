#  15) Write a Python program to show multiple inheritance. 

class father:
   
    def Father(self):
        print("it is father class")

class mother:

    def Mother(self):
        print("it is mother class")



class child(father,mother):

    def Child(self):
        print("it is child class")


    
c=child()
c.Father()
c.Mother()
c.Child()