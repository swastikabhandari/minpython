#oop ko concept use garera 
#difference between break and return 
#LMS --> Library management system for admin 
#Database for every library should be different 
#use the oop concepts 
lms_list = []
class Book:
    def __init__(self,name,author,price):
        self.name = name
        self.author = author
        self.price = price
class ebook(Book):
    def __init__(self,name,author,price,size):
        super().__init__(name,author,price)
        self.size = size
class LMS:
    def __init__(self,name,address):
        self.name = name
        self.address =  address
        self.books = []
    def add_book(self,name,author,price,type):
        if type == 'p':
            book =Book(name,author,price)
            self.books.append(book)
        else:
            size = input("Enter book size:")
            ebook = Book(name,author,price,size)
            self.books.append(ebook)
    def view_book(self):
        for book in self.books:
            print(f" Name: {book.name}")
            print(f" Author: {book.author}")
            print(f"price:{book.price}")
            if ebook in str(book):
                print(f"size: {book.size}")
    def search_book(self):
        name = input("Enter book name to search:")
        # found = False
        for book in self.books:
            if book.name == name:
                index = self.books.index(book)
                print(f"{book.name} found in {index}")
                break
            else:
                print("Book not found")
    def remove_book(self,name):
        removed = False
        if book in self.books:
            if book.name == name:
                self.books.remove(books)
                
while True:
    choice = input("Enter 1 to create and 2 to visit the library and 3 to exit")
    match choice:
        case '1':
            name = input("Enter the name of LMS.")
            address = input("Enter the address of LMS.")
            lms = LMS(name,address)
            lms_list.append(lms)
            print(lms_list)
        case '2':
            print("Here are the list of libraries. Which one do you eant to visit?")
            for library in lms_list:
                print(lib.name)
            lms_name = input("Which one do you want to visit?")
            visited = False
            for lib in lms_list:
                if lib.name == lms_name:
                    print(f"{lib.name} LMS visited")
                    visited = True
                    while True:
                        choice = input("Enter 1 to add book, 2 to search book, 3 to remove book , 4 to view book and 5 to exit")
                        match choice:
                            case '1':
                                name = input("Enter book name:")
                                author = input("Enter author name:")
                                price = int(input("Enter the price"))
                                type = input("Enter book type(p/o)").lower()
                                if type != "p" or type != "o":
                                    print("Invalid input")
                                    continue
                                lib.add
                        

                                lib.add_book()
                            case '2':
                                lib.search_book()
                            case '3':
                                name = input("Enter a book to remove")

                            case '4':
                                lib.View_books()
                            case '5':
                                print("Thankypu for using our LMS")
                                break
                            case _:
                                print("Invalid input")
            if not visited:
                print("LMS not found.")
        case '3':
            print("Thankyou")
            break
        case _:
            print("Invalid input provided.")
