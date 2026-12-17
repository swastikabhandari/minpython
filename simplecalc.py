# Do the calculator operation using functions and loops in python 
def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def product(a,b):
    return a*b
def division(a,b):
    return a/b
while True:
    choice = input("Enter choice 1 for add, 2 for subtract, 3 for multiply and 4 for division")
    if choice in ('1','2','3','4'):
        try:
            num1 = float(input("Enter the first number:"))
            num2 = float(input("Enter the second number:"))
        except ValueError:
            print("Invalidd input.")
            continue
        if choice == '1':
            print("The sum of",num1,"+",num2,"=",add(num1,num2))
        elif choice == '2':
            print("The difference of",num1,"-",num2,"=",subtract(num1,num2))
        elif choice == '3':
            print("The product of",num1,"*",num2,"=",product(num1,num2))
        elif choice == '4':
            print("The division of",num1,"/",num2,"=",division(num1,num2))
    else:
        print("invalid input")
