#take a number from the user 
#check if it is prime or not 
#if it isn't prime then display all its factors 
number = int(input("Enter the number:"))
factors = []
is_prime = True
if number<=1:
    print("Not a prime number.")
    is_prime = False
else:
    for i in range(2,number):
        if number % i == 0:
            is_prime = False
            break
    factors.append(i)
    print(factors)
if is_prime:
    print("Prime number")

else:
    print("Not a prime number")
