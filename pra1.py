#WAP that takes 10 numbers from the user,counts 
#how many are odd and how many are even
#calculate the sum seperately
# display the largest number entered 

i = 0
odd_count = 0 
even_count = 0
sum_odd = 0
sum_even = 0
while i<10:
    number = int(input("Enter the number:"))
    i+=1

    if number % 2 == 0:
            even_count+=1
            sum_even+=number
    else:
            odd_count+=1
            sum_odd+=number
    if i == 1:
           largest = number
    elif number>largest:
           largest = number
   

print("The no.of odd number is:",odd_count)
print("The no.of even number is:",even_count)
print("The sum of odd number is :",sum_odd)
print("The sum of even number is:",sum_even)
    
print("The largest number is:",largest)   

        