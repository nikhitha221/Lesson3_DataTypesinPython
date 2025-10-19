name = "Nikhitha"
age = 14
student = True
weight = 10.14
print("Your name is", name , "and the data the type is" , type(name))
print("Your age is", age , "and the data the type is" , type(age))
print("Your student is", student , "and the data the type is" , type(student))
print("Your weight is", weight , "and the data the type is" , type(weight))

print("\n\n\nAfter typecasting\n\n\n")
age = float(age)
print("Your age is", age , "and the data the type is" , type(age))
student = str(student)
print("Your student is", student , "and the data the type is" , type(student))
weight = int(weight)
print("Your weight is", weight , "and the data the type is" , type(weight))
name = bool(name)
print("Your name is", name , "and the data the type is" , type(name))