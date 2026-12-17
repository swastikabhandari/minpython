#comments
''' 
print("swastika")
name = int(input("Enter you name:"))
print(name)
#python is interpretad language cause in python code executes line by line
#data types in python 
#typecasting in python 
#methods of typecastine 
'''
# day-2 

''' it is string but can be used as comment '''
#data types 
'''
int, float, str, bool
bool->two values either true or false 
'''
'''
num1 = float(input("Enter number 1:"))
num2 = float(input("Enter number 2:"))
result = num1+num2
print(result)
print(type(result))
print(type(bool("hahaha")))
'''
#operators in python 
#arithmetic operator --> +,-,*,%(modular division),**(pow)-->exponent ,//-->floor value
# '''
# print(2+5)
# print(2-5)
# print(2*5)
# print(5/2)
# print(5%2)
# print(5//2)
# print(5**2)
# '''

#Assignment operator--> =,+=,-=,/=,%=

# comparision operator--> ==, >= ,<=, < ,> ,!=
#comparision operator gives result always on the boolean values 
#Logical operators --> and , or , not 
# AND and OR works on two conditions but NOT works on single condition 


#membership operator --> in and not in 
# membership operator works in group operator and it just says that either the element is in the set or not

#group data type --> consisting multiple element of same data type 
# list1 = [1,2,3,4,5]
# print(3 in list1)
# print(3 not in list1)

#identity operator -->  is , is not 
# works similar to  ==, !=
#identity operator also works on the group data type 
# ==, != commpares the value , it checks the memory location 

# a = [1,2,3,4,5]
# b = [1,2,3,4,5]
# c=a
# print(a is b)
# print(a==b)
# print(c is a )
# print(c==a)
#types of data types 
#1. mutable data types --> The data type that can be modified after the creation 
#2. Immutable data types --> The data type that can't be modified after the creation of it 
#it can be modified only after the creation of the object , but original can't be changed or updated 
#methods 

# decorator are the function that takes another function and update it ad reeturn it 

def hello():
    print("Hello world")
def greet(fx):
    def mfx():
        print("Good morning")
        fx()
        print("Thanks for using this function")
    return mfx
def add(a,b):
    print(a+b)
hello()

