#multiplication table that is input by the user 


# num = int(input("Enter a number:"))
# for mul in range(1,11):
#     print(f"{num}*{mul}={num*mul}")


num = int(input("Enter the number:"))
iteration = int(input("Enter upto what value table you need"))
for mul in range(1,iteration+1):
    print(f"{num}*{mul}={num*mul}")