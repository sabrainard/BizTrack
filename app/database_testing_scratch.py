from database.database import DB_PATH
from models.customer import Customer
from models.orders import Orders
from database import database as db


import sqlite3



if __name__ == "__main__":

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    #order_test = Orders(
        #order_id = None,
        #customer_id= 1,
        #order_date="2026-03-27",
        #order_status= "completed",
        #product_name="Planter",
        #materials_fee= 20.99,
        #labor_fee= 87.23,
        #delivery_fee= 25.00,
        #total= None,
        #amount_paid= 0.00,
        #payment_method= "Credit Card"
    #)

    #db.search_order(stephanie)
    #conn.commit(
    cur.execute("""
    SELECT *
    FROM customers;
    """)
    #conn.commit()

    print(cur.fetchall())

