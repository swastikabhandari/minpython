#function 
# def outer_function():
#     message = "Hi"
#     def inner_function():
#         print(message)
#     return inner_function()

# my_func = outer_function()


# def talk(phrase):
#     def say(word):
#         print(word)
#     words = phrase.split(' ')
#     for word in words:
#         say(word)

# talk('Im going to buy the milk') 

# def count():
#     count = 0
#     def increment():
#         nonlocal count
#         #tyo baira ko count vanne var access garna lai non local keyword is used 
#         count = count + 1
#         print(count)
#     increment()
# count()

