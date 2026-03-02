import pymysql

# ---------------- DATABASE CONNECTION ----------------
def connect_db():
    return pymysql.connect(
        host="localhost",
        port=5000,
        user="root",
        password="Manojinternship@8"
    )

# ---------------- CREATE DATABASE & TABLES ----------------
def setup_database():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("CREATE DATABASE IF NOT EXISTS ecommerce_db")
    cursor.execute("USE ecommerce_db")

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) UNIQUE,
            password VARCHAR(50),
            role VARCHAR(20)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products(
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            price FLOAT,
            quantity INT
        )
    """)

    # Insert default admin if not exists
    cursor.execute("""
        INSERT IGNORE INTO users(username,password,role)
        VALUES('admin','admin123','admin')
    """)

    conn.commit()
    conn.close()

# ---------------- CONNECT TO ecommerce_db ----------------
def connect_ecommerce():
    return pymysql.connect(
        host="localhost",
        port=5000,
        user="root",
        password="Manojinternship@8",
        database="ecommerce_db"
    )

# ---------------- REGISTER ----------------
def register():
    conn = connect_ecommerce()
    cursor = conn.cursor()

    username = input("Enter Username: ")
    password = input("Enter Password: ")
    role = input("Enter Role (buyer/seller): ")

    cursor.execute("INSERT INTO users(username,password,role) VALUES(%s,%s,%s)",
                   (username, password, role))
    conn.commit()
    conn.close()

    print("User Registered Successfully!")

# ---------------- LOGIN ----------------
def login():
    conn = connect_ecommerce()
    cursor = conn.cursor()

    username = input("Username: ")
    password = input("Password: ")

    cursor.execute("SELECT role FROM users WHERE username=%s AND password=%s",
                   (username, password))
    result = cursor.fetchone()
    conn.close()

    if result:
        print("Login Successful!")
        return result[0]
    else:
        print("Invalid Credentials!")
        return None

# ---------------- SELLER MENU ----------------
def seller_menu():
    conn = connect_ecommerce()
    cursor = conn.cursor()

    while True:
        print("\n1. Add Product")
        print("2. Update Product")
        print("3. Delete Product")
        print("4. View Products")
        print("5. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Product Name: ")
            price = float(input("Price: "))
            quantity = int(input("Quantity: "))

            cursor.execute("INSERT INTO products(name,price,quantity) VALUES(%s,%s,%s)",
                           (name, price, quantity))
            conn.commit()
            print("Product Added Successfully!")

        elif choice == "2":
            pid = int(input("Product ID: "))
            new_price = float(input("New Price: "))

            cursor.execute("UPDATE products SET price=%s WHERE id=%s",
                           (new_price, pid))
            conn.commit()
            print("Product Updated!")

        elif choice == "3":
            pid = int(input("Product ID to Delete: "))
            cursor.execute("DELETE FROM products WHERE id=%s", (pid,))
            conn.commit()
            print("Product Deleted!")

        elif choice == "4":
            cursor.execute("SELECT * FROM products")
            for product in cursor.fetchall():
                print(product)

        elif choice == "5":
            break

    conn.close()

# ---------------- BUYER MENU ----------------
def buyer_menu():
    conn = connect_ecommerce()
    cursor = conn.cursor()

    while True:
        print("\n1. Search Product")
        print("2. View All Products")
        print("3. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter product name: ")
            cursor.execute("SELECT * FROM products WHERE name LIKE %s",
                           ('%' + name + '%',))
            results = cursor.fetchall()

            if results:
                for product in results:
                    print(product)
            else:
                print("No products found.")

        elif choice == "2":
            cursor.execute("SELECT * FROM products")
            for product in cursor.fetchall():
                print(product)

        elif choice == "3":
            break

    conn.close()

# ---------------- ADMIN MENU ----------------
def admin_menu():
    conn = connect_ecommerce()
    cursor = conn.cursor()

    while True:
        print("\n1. View Users")
        print("2. Delete User")
        print("3. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            cursor.execute("SELECT * FROM users")
            for user in cursor.fetchall():
                print(user)

        elif choice == "2":
            uid = int(input("Enter User ID to Delete: "))
            cursor.execute("DELETE FROM users WHERE id=%s", (uid,))
            conn.commit()
            print("User Deleted!")

        elif choice == "3":
            break

    conn.close()

# ---------------- MAIN ----------------
setup_database()   # Automatically creates DB & tables

while True:
    print("\n===== E-Commerce System =====")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        register()

    elif choice == "2":
        role = login()

        if role == "seller":
            seller_menu()
        elif role == "buyer":
            buyer_menu()
        elif role == "admin":
            admin_menu()

    elif choice == "3":
        print("Exiting System...")
        break