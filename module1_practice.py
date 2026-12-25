
print("Hello, my name is Boboye")
print("Let's Explore With Boboye!")
name = "Boboye"
town = "Oka Akoko"
print("My name is" , name)
print("I come from" , town)
age = 51
print("Next year I will be" , age + 1)

# Topic 6 : Modules and Import
import math

print(math.sqrt(25))
print(math.sqrt(100))
print(math.pi)

# Topic 7: File Handling
file = open(" notes.txt" , "w")
file.write("Hello Grandma\n")
file.write("Python is sweet\n")
file.close()

file = open("notes.txt" , "r"
print(file.read())
file.close()

# Topic 8: Exception Handling
try:
   result = 10/0
   print(result)
   except:
       print("You cannot divide by zero")
