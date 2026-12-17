#polymorphism
# class Dog:
#     def eat(self):
#         print("Dog is eating bones")
# class cat:
#     def eat(self):
#         print("Cat is drinking milk")
# class Human:
#     def eat(self):
#         print("Human is eating food")

# d1 = Dog()
# d1.eat()
# c1 = cat()
# c1.eat()
# h1 = Human()
# h1.eat()


#Abstraction--> The main idea of abstraction is showing that is needed only by hiding the implementation deatils 
#the parent class should inherit from ABC(Abstract base class)
#parent class should have at least one abstract class 
#the child class should inherit from parent class 
#if all three condition satisfies every class that inherits
#from paremt should have abstract method 

# from abc import ABC, abstractmethod

# class parent(ABC):
#     @abstractmethod
#     def display(self):
#         print("Displaying from parent class")
# class child1(parent):
#     def display(self):
#         print("Displaying from child1")

# c1 = child1()
# c1.display()


#Magic methods 
#The method that starts and ends with __ and executes
#automatically under certain condition 
#__init__ => Executes automatically when an object is created
#__str__
#+ -> __add__
#for every method you get an magic method 
class Number:
    def __init__(self,value):
        self,value = value

    # def __str__(self): #__Str__ is automatically execcuted when an object is printed
a = Number(10)
print(a)
#str always returns a value 
