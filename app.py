import sqlite3

current_user = ""


def create_tables():
    db = sqlite3.connect("shop.db")
    cursor = db.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        product TEXT,
        price REAL
    )
    """)

    cursor.execute(
        "INSERT OR IGNORE INTO users (username, password) VALUES ('admin', '1234')"
    )

    db.commit()
    db.close()


def register():
    print("\n=== REGISTER ===")
    username = input("Create username: ")
    password = input("Create password: ")

    db = sqlite3.connect("shop.db")
    cursor = db.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, password)
        )
        db.commit()
        print("Account created successfully!")
    except sqlite3.IntegrityError:
        print("Username already exists!")

    db.close()


def login():
    global current_user

    print("\n=== LOGIN ===")
    username = input("Enter username: ")
    password = input("Enter password: ")

    db = sqlite3.connect("shop.db")
    cursor = db.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username = ? AND password = ?",
        (username, password)
    )

    user = cursor.fetchone()
    db.close()

    if user:
        current_user = username
        print("Login successful!")
        dashboard()
    else:
        print("Invalid username or password!")


def view_products():
    print("\n=== PRODUCTS ===")
    print("1. Laptop - 500 Euro")
    print("2. Phone - 300 Euro")
    print("3. Headphones - 50 Euro")


def checkout():
    global current_user

    view_products()
    choice = input("Choose product to buy: ")

    if choice == "1":
        product = "Laptop"
        price = 500
    elif choice == "2":
        product = "Phone"
        price = 300
    elif choice == "3":
        product = "Headphones"
        price = 50
    else:
        print("Invalid product!")
        return

    db = sqlite3.connect("shop.db")
    cursor = db.cursor()

    cursor.execute(
        "INSERT INTO orders (username, product, price) VALUES (?, ?, ?)",
        (current_user, product, price)
    )

    db.commit()
    db.close()

    print(f"You bought {product} for {price} Euro")
    print("Order saved successfully!")


def view_orders():
    global current_user

    db = sqlite3.connect("shop.db")
    cursor = db.cursor()

    cursor.execute(
        "SELECT product, price FROM orders WHERE username = ?",
        (current_user,)
    )

    orders = cursor.fetchall()
    db.close()

    print("\n=== MY ORDERS ===")

    if len(orders) == 0:
        print("No orders found.")
    else:
        for order in orders:
            print(f"Product: {order[0]} | Price: {order[1]} Euro")


def dashboard():
    while True:
        print("\n=== DASHBOARD ===")
        print("1. View Products")
        print("2. Checkout")
        print("3. View Orders")
        print("4. Logout")

        choice = input("Choose an option: ")

        if choice == "1":
            view_products()
        elif choice == "2":
            checkout()
        elif choice == "3":
            view_orders()
        elif choice == "4":
            print("Logged out.")
            break
        else:
            print("Invalid option!")


def main_menu():
    while True:
        print("\n=== MAIN MENU ===")
        print("1. Login")
        print("2. Register")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            login()
        elif choice == "2":
            register()
        elif choice == "3":
            print("Program closed.")
            break
        else:
            print("Invalid option!")


create_tables()
main_menu()