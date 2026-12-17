#functions --> functions are a block of code that performs specific task 
#To define a function we use keyword def 
# def function_name(parameters(optional)):
#     code to be executed
# we need to call the fxn for it to work , instead of just defining it 
# function_name(arguments(optional)
#arguments are the values passed to the function 
#parameters are optional in a fxn 

# def sum(a,b):
#     print(a+b)
# sum(4,8)

#giving default value for parameters 
# def sum(a=5,b=13):
#     print(a+b)
# sum(3,5)

#types of arguments 
#1. positional argument--> parameter receive the argument based on their position
#2. Keyword arguments --> key-> parameter rakhera value pass garne key value pair ma hunxa 


#keyword argument ma posiiton doesn't matter key value pair 


#types of function
# built in functions --> the functions that are predefined in python , eg: print, input, dict, append, update, get etc.
#user defined functions--. functions defined by the programmer are called user defined function 


# non-returnable function--> the function that don't return any value is non-returnable 
# return keyword is not used 
# returnable function-->the function that returns some value and return keyword is used 
#return keyword returns the value from where it is being called 
# def sum(a,b):
#     return a+b 
# result = sum(3,6)
# print(result)

#Args--> Arguments--> represented by *
#kwargs--> keyword arguments --> represented by **
def func(*args,**kwargs):
    print("Args=",args)
    print("kwargs=",kwargs)
func(1,2,3,a=7,b=7)

# args receive in form of tuple 
#kwargs reeive in form of dictionary 


#atm ko fxn bata implement 



