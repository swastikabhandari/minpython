#exception handling/error handling 
#try--> it contains code that might arise an error 
#except--> if error occurs then except block executes 
#else try block executes 
#finally--> this block runs anyways..

#list comprehesnsion = > writing keyword inside loop

# list1 = [i for i in range(1,101)]
# print(list1)

#general error handling ma chai sabai error lai eutai except block le handle garxa 

#specific error handling 
#except Error_name:
# code of block to be executed 
#with built-in message 


# try:
#     num1 = int(input("Enter first number:"))
#     num2 = int(input("Enter second number:"))
#     print(num1/num2)
# except:
#     print("Error has occured within a code.")


#concept of oop in python as python is object oriented language
# class students: #its attribute 
#     name = "swastika Bhandari"
#     age = 20
#     gender = "female"

#     def read():#its method
#         print("I'm reading a book")

    #class create garera it doesn't work and then we have to create object for the class to use its properties 

# std1 = students()
# print(std1)
# print(std1.name)

#object attributes and class attribute 



#constructor and decorator in python 


#constuctor is the special type of method that executes automatically when an object is created.
#we have only one constructor that is __init__
#constructor is used to define object arguments. 

# class students:
#     def __init__(self,name,age,gender):
#         self.name = name
#         self.age = age
#         self.gender = gender
#         def display(self):
#             print(f"Name={self.name}")
#             print(f"Age={self.age}")
#             print(f"Gender={self.gender}")
# std1 = students("Swastika Bhandari",20,"Female")
# print(std1.display)
# std2 = students("ffjdhfsdj",78,"female")
# print(std2.display)

# display attribute not present 










#deorator 
# decorator is a fxn that receives another function as an argument 
#decorator modifies the received code without changing its actual code
#decorator has the nested wrapper fnction that modifies the receieved function
#decorator returns the wrapper function
#we use decorator by @ as prefix to the decorator_name just above the function 


# def my_decorator(func):
#     def wrapper():
#         for i in range(5):
#             func()
#     return wrapper
# @my_decorator
# def abc():
#     print("hahdjsf")

# abc()



#decorators mostly used in python 
#staticmethod 
#abstractmethod-->during abstraction 

#static method 
#self parameter use nahuda we can use this 


#Inheritance 
#the child class inherities the properties from the base class 
#Types of inheritance 
#single inheritance --> one child class inherits from only one parent class 
#multiple inheritance --> one child class inherits from multiple parent class 
#multilevel inheritance -> first parent class inherits from grandparent class and 
#if child inherits from parent class, then child can access the properties of the grandparent class 


#Note: The object first searches for the properties  in their own class 
#single inheritance 
# class parent:
#     name = "parent"
#     def display(self):
#         print("I'm displaying from the parent class")

# class child(parent):
#     # name = "child"
#     def display(self):
#         print("I'm displaying from child class")
# c1 = child()
# print(c1.name)


#multiple inheritance 
class parent1():
    name="parent1"
    @staticmethod
    def display():
        print("I'm displaying from parent1")


class parent2():
    name="parent2"
    @staticmethod
    def display():
        print("I'm displaying from parent2")

class child(parent1,parent2):
    name="child"
    @staticmethod
    def display():
        print("I'm displaying from child")

c1 = child()
print(c1.name)
#super method --> what it does and how does it work 
#multilevel inheritance 
#e-commerce system using file handling
