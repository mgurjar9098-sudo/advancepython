#  Write a Python program to handle file exceptions and use the finally block for closing 
# the file. 

file=None
try:
    filename=input("enter the filename : ")
    file=open(filename,'r')
    data=file.read()
    print(data)

except FileNotFoundError:
    print("file does not exits!")

finally:
     if file:
        file.close()
        print("File closed successfully (finally block executed).")
     else:
        print("No file to close.")
