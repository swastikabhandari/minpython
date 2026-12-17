import json
def read_data(filename):
    try:
        file = open(filename, "r")
        content = file.read()
        file.close()
        list_data = content.split("*")
        records = []
        for i in list_data:
            if i != "":
                dict_i = json.loads(i)
                records.append(dict_i)
        return records
    except FileNotFoundError:
        return []
    
def write_data(filename, records):
    temp_data = ""

    for i in records:
        temp_data += json.dumps(i) + "*"

    file = open(filename, "w")
    file.write(temp_data)
    file.close()
def register():
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    users = read_data("credentials.txt")
    for i in users:
        if i.get("username") == username:
            print("Username already exists! Try another username.")
            return
    user_data = {
        "username": username,
        "password": password
    }
    users.append(user_data)
    write_data("credentials.txt", users)
    print("Registration successful!")
def login():
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    users = read_data("credentials.txt")
    is_login = False
    for i in users:
        if i.get("username") == username and i.get("password") == password:
            print("\nLogin Successful!")
            print("Welcome", username)
            is_login = True
            ecommerce_menu(username)
            break
    if not is_login:
        print("Login Failed! Invalid username or password.")
def add_product(username):
    products = read_data("products.txt")
    user_found = False
    for i in products:

        if i.get("username") == username:
            user_found = True

            product_name = input("Enter product name: ")
            if product_name in i["products"]:
                print("Product already exists!")
                return

            price = float(input("Enter product price: "))
            quantity = int(input("Enter product quantity: "))
            product_details = {
                "price": price,
                "quantity": quantity
            }
            i["products"][product_name] = product_details
            break
    if not user_found:
        product_name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        quantity = int(input("Enter product quantity: "))

        user_data = {
            "username": username,
            "products": {
                product_name: {
                    "price": price,
                    "quantity": quantity
                }
            }
        }
        products.append(user_data)
    write_data("products.txt", products)
    print("Product added successfully!")

def view_products(username):
    products = read_data("products.txt")
    for i in products:
        if i.get("username") == username:
            if len(i["products"]) == 0:
                print("No products available")
                return
            print("\n Your products are")
            for name, details in i["products"].items():
                print("Product Name:", name)
                print("Price:", details["price"])
                print("Quantity:", details["quantity"])
            return
    print("No products available")
def remove_product(username):
    products = read_data("products.txt")
    for i in products:
        if i.get("username") == username:
            if len(i["products"]) == 0:
                print("No products available")
                return
            print("\nYour Products:")
            for name in i["products"]:
                print("-", name)
            product_name = input("Enter product name to remove: ")
            if product_name in i["products"]:
                del i["products"][product_name]
                write_data("products.txt", products)
                print("Product removed successfully")
            else:
                print("Product not found")
            return
    print("No products available")
def ecommerce_menu(username):
    while True:
        print("\nE-commerce system")
        print("1. Add Product")
        print("2. Remove Product")
        print("3. View Products")
        print("4. Logout")
        choice = input("Enter your choice: ")
        match choice:
            case "1":
                add_product(username)
            case "2":
                remove_product(username)
            case "3":
                view_products(username)
            case "4":
                print("Logged out successfully")
                break
            case _:
                print("Invalid Input")
while True:
    print("\nWelcome to e-commerce system")
    print("1. Register")
    print("2. Login")
    print("3. Exit")
    choice = input("Enter your choice: ")
    match choice:
        case "1":
            register()
        case "2":
            login()
        case "3":
            print("Thank you for visiting!")
            break
        case _:
            print("Invalid Input")
