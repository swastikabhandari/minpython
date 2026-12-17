#match case--> similar to switch case of c 
'''
a = int(input("Enter first number:"))
b = int(input("Enter second number"))
choice = input("Enter 1 for addition, 2 for subtraction, 3 for multiplication and 4 for division")
# choice is in string and case 1 is int so no o/p shown so case '1' acts as string and done
match choice:
    case '1': 
        print("Addition=",a+b)
    case '2':
        print("subtraction =",a-b)
    case '3':
        print("multiplication=",a*b)
    case '4':
        if b==0:
            print("b can't be 0")
        else:
            print("dividion =",a/b)
    case _:
        print("no operation")
        '''
#group data types--> set, dict, list, 
#iteration--> one complete cycle of loop 
#iterator--> variable that strores the value while the loop is executing 
#loops--> execute certain portion of code for the multiple time 
#1. for loop => used when we know the stopping condition
#for iterator in iterable
'''
list1 = [1,3,5,7]
for i in list1:
    print(i)
'''
'''
list1 = {
    "name":"swastika",
    "age":20
}
for i in list1:
    print(i)
    '''
#one value in range is ending value
#two value in range is start value and end value
#three value in range is start, end , and step

#for i in range(5,9):
 #   print(i)
#keywords used in loop--> break and continue
#break terminates the loop 
#continue skips the current iteration
'''
for i in range(5):
    if i==3:
        continue
    print(i)
'''
#while loop 
#it might always execute and never terminate 
#chance for ram crash if while loop is stuck in infinite loop
#dict ma in le keys lai matra check garxa
#2. while loop => used when we don't know the stopping condition

#task--> execute the calculator program 5 times implementing for loop

