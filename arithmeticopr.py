# Take two numbers from the user and perform all arithmetic operation on them
num1 = int(input("Enter first number:"))
num2 = int(input("Enter Second number:"))
sum = num1 + num2
print("The sum of two number is:",sum)
difference = num1 - num2
print("The difference of two number is:",difference)
multiplication = num1 * num2
print("The product of two number is:",multiplication)
division = num1/num2
print("num1 / num2 is",division)
#modulardiv is used for remainder division, returns remainder 
modulardiv = num1 % num2
print("The remainder value is:",modulardiv)
#floordiv gives the round off value just smaller than the value provided if the result is float 
floordiv = num1 // num2
print("The value for floor division is:",floordiv)
exponent = num1**num2
print("The exponent value is:",exponent)
