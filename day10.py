#file handling 
#open(file_path)--> open the file 
#content = read()--> returns the content of the file 
#write("string")--> writes the content in the file 
#close--> closes the file--> close()

#opening  a file in read mode 
# file = open("abc.txt","w")
# content = file.write("hadsfdsf")
# file.close()

# #if file is open in write mode then file gets overwritten and if file doesn't exist then 
#new file is created 
#write doesn't need to be called to storre the value 

# file = open("abc2.txt","a")
# file.write("asddasf")
# file.close()


#JSON--> Java script object notation
#the structure of json is similar to the dictionary
#key:value pair but python consider it as a string 
#we can't write or define JSON by using '' , we should only use "".


#login register using file handling 
while True:
    choice = input("Enter 1 for register, 2 for login and 3 for exit.")
