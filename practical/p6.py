#  Write a Python program to check the current position of the file cursor using tell().

f=open("first.txt",'r')
print(f.tell())
data=f.read()
print(f.tell())
print(data)