import sqlite3
from pathlib import Path
from contextlib import closing

DB_PATH = Path(__file__).resolve().parent / "biztrack.db"


# Enable connection and foreign key helper
def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row
    return conn


# Create tables
def create_tables():
    with closing(get_db_connection()) as conn:
        with conn:
            cur = conn.cursor()

            # Creates customers table
            cur.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                customer_id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
                company TEXT NULL,
                first_name TEXT NOT NULL ,
                last_name TEXT NOT NULL ,
                street_address TEXT,
                street_address_line_two TEXT,
                city TEXT,
                state TEXT,
                zip_code TEXT,
                phone  TEXT NOT NULL,
                email TEXT NOT NULL
            );
        """)

            # Creates orders table
            cur.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                order_id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
                customer_id INTEGER NOT NULL,
                order_date TEXT,
                order_status TEXT,
                product_name TEXT,
                materials_fee REAL,
                labor_fee REAL,
                delivery_fee REAL,
                total REAL,
                amount_paid REAL,
                payment_date TEXT,
                payment_method TEXT,
                balance_due REAL,
                
                FOREIGN KEY (customer_id)
                    REFERENCES customers(customer_id)
            );
        """)
            conn.commit()


# Create customer record
def add_customer(customer):
    with closing(get_db_connection()) as conn:
        with conn:
            cur = conn.cursor()
            cur.execute(
                """
                INSERT INTO customers (
                    company,
                    first_name,
                    last_name,
                    street_address,
                    street_address_line_two,
                    city,
                    state,
                    zip_code,
                    phone,
                    email
                 )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    customer.company,
                    customer.first_name,
                    customer.last_name,
                    customer.street_address,
                    customer.street_address_line_two,
                    customer.city,
                    customer.state,
                    customer.zip_code,
                    customer.phone,
                    customer.email,
                ),
            )

            customer_id = cur.lastrowid

        return customer_id


# Read customer record
def get_customer(customer_id):
    with closing(get_db_connection()) as conn:
        with conn:
            cur = conn.cursor()
            cur.execute(
                """
            SELECT * FROM customers
            WHERE customer_id = ?
            """,
                (customer_id,),
            )
            customer = cur.fetchone()
            return customer


# Return all customers
def get_all_customers():
    with closing(get_db_connection()) as conn:
        with conn:
            cur = conn.cursor()
            cur.execute("""
                SELECT * FROM customers
                """)
            customers = cur.fetchall()
            return customers


# Update customer record
def update_customer(customer_id, customer):
    with closing(get_db_connection()) as conn:
        with conn:
            cur = conn.cursor()
            cur.execute(
                """
                UPDATE customers 
                SET company = ?, 
                    first_name = ?, 
                    last_name = ?, 
                    street_address = ?, 
                    street_address_line_two = ?, 
                        city = ?, 
                    state = ?, 
                    zip_code = ?, 
                    phone = ?, 
                    email = ?
                WHERE customer_id = ?
            """,
                (
                    customer.company,
                    customer.first_name,
                    customer.last_name,
                    customer.street_address,
                    customer.street_address_line_two,
                    customer.city,
                    customer.state,
                    customer.zip_code,
                    customer.phone,
                    customer.email,
                    customer_id,
                ),
            )

            return cur.rowcount


# Delete customer record
def delete_customer(customer_id):
    with closing(get_db_connection()) as conn:
        with conn:
            cur = conn.cursor()
            cur.execute(
                """
                DELETE FROM customers
                WHERE customer_id = ?
            """,
                (customer_id,),
            )


# Search customer records
def search_customer(query):

    search_value = f"%{query}%"
    parameters = [search_value] * 5

    sql_query = """
    SELECT * FROM customers
    WHERE company LIKE ?
    OR first_name LIKE ?
    OR last_name LIKE ?
    OR REPLACE(REPLACE(REPLACE(REPLACE(
        customers.phone, '(', ''), ')', ''), '-', ''), ' ', '') LIKE ?
    OR email LIKE ?
    """

    with closing(get_db_connection()) as conn:
        with conn:
            cur = conn.cursor()
            cur.execute(sql_query, parameters)

            return cur.fetchall()


# Create order
def add_order(order):
    with closing(get_db_connection()) as conn:
        with conn:
            cur = conn.cursor()
            cur.execute(
                """
                INSERT INTO orders (
                    customer_id,
                    order_date,
                    order_status,
                    product_name,
                    materials_fee,
                    labor_fee,
                    delivery_fee,
                    total,
                    amount_paid,
                    payment_date,
                    payment_method,
                    balance_due
                 )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    order.customer_id,
                    order.order_date,
                    order.order_status,
                    order.product_name,
                    order.materials_fee,
                    order.labor_fee,
                    order.delivery_fee,
                    order.total,
                    order.amount_paid,
                    order.payment_date,
                    order.payment_method,
                    order.balance_due,
                ),
            )

            order_id = cur.lastrowid

        return order_id


# Get order
def get_order(order_id):
    with closing(get_db_connection()) as conn:
        with conn:
            cur = conn.cursor()
            cur.execute(
                """
                SELECT 
                    orders.order_id,
                    orders.order_date,
                    orders.order_status,
                    orders.product_name,
                    orders.materials_fee,
                    orders.labor_fee,
                    orders.delivery_fee,
                    orders.total,
                    orders.amount_paid,
                    order.payment_date,
                    orders.payment_method,
                    customers.customer_id,
                    customers.first_name,
                    customers.last_name,
                    customers.phone,
                    customers.email

                FROM orders

                INNER JOIN customers
                    ON orders.customer_id = customers.customer_id
                
                WHERE orders.order_id = ?
            """,
                (order_id,),
            )

            return cur.fetchone()


# Return all orders
def get_all_orders():
    with closing(get_db_connection()) as conn:
        with conn:
            cur = conn.cursor()
            cur.execute("""
                SELECT 
                    orders. *,
                    customers.first_name,
                    customers.last_name

                FROM orders

                INNER JOIN customers
                    ON orders.customer_id = customers.customer_id

                ORDER BY orders.order_id

                """)
            orders = cur.fetchall()
            return orders


# Update order record
def update_order(order_id, order):
    with closing(get_db_connection()) as conn:
        with conn:
            cur = conn.cursor()
            cur.execute(
                """
                UPDATE orders  
                SET order_date = ?, 
                    order_status= ?, 
                    product_name= ?,
                    materials_fee = ?, 
                    labor_fee = ?, 
                    delivery_fee = ?, 
                    total = ?, 
                    amount_paid = ?,
                    payment_date = ?, 
                    payment_method = ? 
                    
                WHERE order_id = ?
            """,
                (
                    order.order_date,
                    order.order_status,
                    order.product_name,
                    order.materials_fee,
                    order.labor_fee,
                    order.delivery_fee,
                    order.total,
                    order.amount_paid,
                    order.payment_date,
                    order.payment_method,
                    order_id,
                ),
            )
            return cur.rowcount


# Delete order record
def delete_order(order_id):
    with closing(get_db_connection()) as conn:
        with conn:
            cur = conn.cursor()
            cur.execute(
                """
                DELETE FROM orders 
                WHERE order_id = ?
            """,
                (order_id,),
            )


# Search customer records
def search_order(query):

    search_value = f"%{query}%"
    parameters = [search_value] * 6

    sql_query = """
        SELECT 
            orders.*,
            customers.first_name,
            customers.last_name,
            customers.phone,
            customers.email

        FROM orders
        
            INNER JOIN customers
                ON orders.customer_id = customers.customer_id

        WHERE orders.order_id LIKE ?
            OR orders.product_name LIKE ?
            OR customers.first_name LIKE ?
            OR customers.last_name LIKE ?
            OR REPLACE(REPLACE(REPLACE(REPLACE(
                customers.phone, '(', ''), ')', ''), '-', ''), ' ', '') LIKE ?
            OR customers.email LIKE ?
    """

    with closing(get_db_connection()) as conn:
        with conn:
            cur = conn.cursor()
            cur.execute(sql_query, parameters)

            return cur.fetchall()


create_tables()
