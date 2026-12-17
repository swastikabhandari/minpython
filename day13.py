#multilevel inheritance and super method 
#First parent class inherits from Grandparent class 
#then child inherits from the parent class 
#so child can access the properties of grandparent also 

# class A:
#     name = "A"
#     def show(self):
#         print("I'm showing from A")
# class B(A):
#     name = "B"
#     def show(self):
#         print("I'm showing from B")
# class C(A):
#     name = "c"
#     def show(self):
#         print("I'm showing from c")
# class D(B,C):
#     name = "D"
#     def show(self):
#         print("I'm showing from D")

#super class 
#It follows mro chain 
#once the method of parent class executes comepletely it fall back to the child class 
# class A:
#     def show(self):
#         print("A")
# class B(A):
#     def show(self):
#         super.show()
#         print("B")
# class C(A):
#     def show(self):
#         super.show()
#         print("C")
# class D(B,C):
#     def show(self):
#         super.show()
#         print("D")
# print(D.mro())
# obj = D()
# obj.show()


#Encapsulation 
#the hidden data can't be accessed from outside the class 
#but it can be accessed from inside the class 
#to hide the data we use __ as the prefic of the data 
#THe hidden data can be accessed with the non-hidden data accessing from inside the class 


#with , os
