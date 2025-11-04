import sqlite3

## 1. Create Dummy database
conn = sqlite3.connect('amazon.db')
cursor = conn.cursor()

## 2. Create  Tables 
# Table: Customers, orders, products, oredr_items
cursor.execute(""" CREATE TABLE IF NOT EXISTS Customers (
                    customer_id INTEGER PRIMARY KEY autoincrement,
                    name TEXT,
                    email TEXT,
                    city TEXT,
                    join_date TEXT)""")
cursor.execute(""" CREATE TABLE IF NOT EXISTS Products (
               product_id INTEGER PRIMARY KEY autoincrement,
               name text,
               category text,
               price real)""")
cursor.execute(""" CREATE TABLE IF NOT EXISTS Orders (
               order_id INTEGER PRIMARY KEY autoincrement,
               customer_id INTEGER,
               order_date TEXT,
               total_amount REAL,
               FOREIGN KEY (customer_id) REFERENCES Customers(customer_id))""")
cursor.execute(""" CREATE TABLE IF NOT EXISTS Order_Items (
               order_item_id INTEGER PRIMARY KEY autoincrement,
               order_id INTEGER,
                product_id INTEGER,
               quantity INTEGER,
               subtotal REAL,
               FOREIGN KEY (order_id) REFERENCES Orders(order_id),
               FOREIGN KEY (product_id) REFERENCES Products(product_id))""")

## 3. Insert Dummy Data
cursor.executemany("""
INSERT INTO Customers (name, email, city, join_date) VALUES (?, ?, ?, ?)
""", [
    ('Alice Johnson', 'alice.johnson@example.com','New Yark', '2023-01-15'),
    ('Bob Smith', 'bob.smith@example.com', 'Los Angeles', '2023-02-10'),
    ('Catherine Lee', 'catherine.lee@example.com', 'Chicago', '2023-03-05'),
    ('David Brown', 'david.brown@example.com', 'Houston', '2023-04-01'),
    ('Emma Wilson', 'emma.wilson@example.com', 'Dubai', '2023-05-12'),
    ('Frank Harris', 'frank.harris@example.com', 'Singapore', '2023-06-20'),
    ('Grace Taylor', 'grace.taylor@example.com', 'Delhi', '2023-07-09'),
    ('Henry Davis', 'henry.davis@example.com', 'New Yark','2023-08-14'),
    ('Isabella Moore', 'isabella.moore@example.com', 'Delhi', '2023-09-30'),
    ('Jack Martin', 'jack.martin@example.com', 'Mumbai', '2023-10-22')
])
cursor.executemany("""
INSERT INTO Products (name, category, price) VALUES (?, ?, ?)
""", [
    ('Laptop', 'Electronics', 75000.00),
    ('Smartphone', 'Electronics', 45000.00),
    ('Headphones', 'Accessories', 2500.00),
    ('Desk Chair', 'Furniture', 8000.00),
    ('Coffee Mug', 'Kitchen', 400.00),
    ('Backpack', 'Travel', 1500.00),
    ('Keyboard', 'Electronics', 1200.00),
    ('Running Shoes', 'Footwear', 3500.00),
    ('Wrist Watch', 'Accessories', 7000.00),
    ('Bluetooth Speaker', 'Electronics', 2200.00)
])
cursor.executemany("""
INSERT INTO Orders (customer_id, order_date, total_amount) VALUES (?, ?, ?)
""", [
    (1, '2023-02-01', 47000.00),
    (2, '2023-03-15', 76000.00),
    (3, '2023-04-10', 2500.00),
    (4, '2023-05-01', 9500.00),
    (5, '2023-06-05', 4200.00),
    (6, '2023-07-11', 36500.00),
    (7, '2023-08-25', 7800.00),
    (8, '2023-09-09', 87000.00),
    (9, '2023-10-01', 5400.00),
    (10, '2023-10-25', 22200.00)
])
cursor.executemany("""
INSERT INTO Order_Items (order_id, product_id, quantity, subtotal) VALUES (?, ?, ?, ?)
""", [
    (1, 2, 1, 45000.00),
    (1, 3, 1, 2500.00),
    (2, 1, 1, 75000.00),
    (2, 5, 2, 800.00),
    (3, 3, 1, 2500.00),
    (4, 4, 1, 8000.00),
    (4, 5, 3, 1200.00),
    (5, 10, 2, 4400.00),
    (6, 8, 1, 3500.00),
    (6, 9, 1, 7000.00)
])

conn.commit()
conn.close()

print("Database and tables created with dummy data.")
