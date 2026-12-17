#local variables -->they are defined inside the function
#those variables can be accessed from inside the function only
#global variables --->they are defined outside of the function
#they can be accessed from anywhere 
#defined outside the function 

#types of function
#1. Lamda function--> function in one line
#it is also called as nameless function cause we don't need name to define for this fxn.
#but during the calling of function we need name 
#syntax :
# lambda parameters : operation
#lambda automatically returns the operation ko value 
#lamda is used only for smaller functions 
# for complex function use def function
# sum = lambda a,b:a+b
# result = sum(4,5)
# print(result)
# print(sum(4,5))

#2.map function--> map applies a function to every element of a group data type 
#map takes two arguments , a function and  a group data type 
# list1 = [1,2,3,4,5]
# result = map(lambda x:x**2, list1)
# print(list(result))

# if we don't typecast in map then it returns an object (a memory location so we typecast)
# the value of result as list 

# list2 = [1,4,6,7]
# for i in list2:
#     list2.append(i**2)
# print(list2)

#filter 
#filters the value from the group data type, function that has condition
#filter(function, group data type)

# list1 = [1,2,34,5]
# result = filter(lambda x: x>3, list1)
# print(list(result))


#reduce 
# it reduces the element of a group data type into a single value 
#it converts according to the lambda function 

#reduce(function,group data type)-->we need to import it from the tools 

# from functools import reduce
# result = reduce(lambda x,y:x+y,list1)
# print(result)
#we don't need to typecast in reduce as it gives the value not the object 

# Zip--> It requires multiple list(group data type) of homogeneous length (i.e same length) 
#list ma same no. of element hunu paryo
#zip aafaile chai tuple ma bind garxa but if we typecast then we get it in required data type 
    # list1 = ["swastika","abc","pqr"]
    # list2 = ["maths","science","computer"]
    # list3 = [34,56,78]
    # result = zip(list1,list2,list3)
    # print(list(result))

#file handling
