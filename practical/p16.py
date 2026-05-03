# 16) Write a Python program to show hierarchical inheritance. 


class Animal:

    def walk(self):
        print("animal is walking")


class dog(Animal):

    def bark(self):
        print("dog is barking")


class cat(Animal):

    def mau(self):
        print("cat is mau mau")


d=dog()
d.walk()
d.bark()
c=cat()

c.walk()
c.mau()
