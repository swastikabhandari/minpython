#A program to check weather given number is palindrome or not 
num = int(input("Enter the number:"))
original = num
rev = 0
if num < 0:
    print("Can't find palindromes of negative number")
else:
    while num > 0:
        remainder = num % 10
        rev = (rev*10) + remainder
        num = num //10
    if (original==rev):
        print("The number is palindrome")
    else:
        print("The number is not palindrome")