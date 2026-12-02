from flask import Flask, jsonify, request
from app.database import database as db
from app.models.customer import Customer
from app.models.orders import Orders

app = Flask(__name__)

# Create customer route
@app.route("/customers", methods=["POST"])

def create_customers():

    data = request.get_json()

    customer = Customer(
        company=data.get("company"),
        first_name=data.get("first_name"),
        last_name=data.get("last_name"),
        street_address=data.get("street_address"),
        street_address_line_two=data.get("street_address_line_two"),
        city=data.get("city"),
        state=data.get("state"),
        zip_code=data.get("zip_code"),
        phone=data.get("phone"),
        email=data.get("email")
    )
    
    customer_id = db.add_customer(customer)

    return jsonify({
        "message": "Customer created successfully",
        "customer_id": customer_id
    }), 201

# Get customer route
@app.route("/customers/<int:customer_id>", methods=["GET"])
def get_customers(customer_id):

    customer = db.get_customer(customer_id)

    if not customer:

         return jsonify({
                "message": "Customer not found",
        }), 404

    return jsonify(dict(customer)), 200

# Get all customers route
@app.route("/customers/all", methods=["GET"])
def get_all_customers():

    customers = db.get_all_customers()

    return jsonify([dict(customer) for customer in customers]), 200

# Update customer route
@app.route("/customers/<int:customer_id>", methods=["PUT"])
def update_customers(customer_id):

    data = request.get_json()

    customer = Customer(
            company=data.get("company"),
            first_name=data.get("first_name"),
            last_name=data.get("last_name"),
            street_address=data.get("street_address"),
            street_address_line_two=data.get("street_address_line_two"),
            city=data.get("city"),
            state=data.get("state"),
            zip_code=data.get("zip_code"),
            phone=data.get("phone"),
            email=data.get("email")
        )
    
    updated = db.update_customer(customer_id, customer)

    if updated == 0:
        return jsonify({"message": "Customer not found."}), 404

    return jsonify({"message": "Customer updated successfully."}), 200

# Delete customer route
@app.route("/customers/<int:customer_id>", methods=["DELETE"])
def delete_customers(customer_id):

    deleted = db.delete_customer(customer_id)
    
    if deleted == 0:
           return jsonify({"message": "Customer not found."}), 404
   
    return jsonify({"message": "Customer deleted successfully."}), 200

# Search customers route
@app.route("/customers/search", methods=["GET"])
def search_customers():

    query = request.args.get("query")

    customer = db.search_customer(query=query)
   
    if not customer:
        return jsonify([]), 200
    
    return jsonify([dict(row) for row in customer]), 200

# Create order route
@app.route("/orders", methods=["POST"])
def create_orders():

    data = request.get_json()

    customer_id=data.get("customer_id")

    existing_customer = db.get_customer(customer_id)

    if not existing_customer:
        return jsonify({
            "message": "Customer not found"
        }), 404
    
    order = Orders(
    customer_id=data.get("customer_id"),
    order_date=data.get("order_date"),
    order_status=data.get("order_status"),
    product_name=data.get("product_name"),
    materials_fee=data.get("materials_fee"),
    labor_fee=data.get("labor_fee"),
    delivery_fee=data.get("delivery_fee"),
    amount_paid=data.get("amount_paid"),
    payment_method=data.get("payment_method")

    )

    order_id = db.add_order(order)

    return jsonify({
        "message": "Order created successfully",
        "order_id": order_id
    }), 201

# Get order route
@app.route("/orders/<int:order_id>", methods=["GET"])
def get_orders(order_id):

    order = db.get_order(order_id)

    if not order:
        return jsonify({
                "message": "Order not found",
        }), 404

    return jsonify(dict(order)), 200

# Get all orders route
@app.route("/orders/all", methods=["GET"])
def get_all_orders():

    orders = db.get_all_orders()

    return jsonify([dict(order) for order in orders]), 200

# Update order route
@app.route("/orders/<int:order_id>", methods=["PUT"])
def update_orders(order_id):

    data = request.get_json()

    customer_id=data.get("customer_id")
    
    existing_customer = db.get_customer(customer_id)
    
    if not existing_customer:
        return jsonify({
            "message": "Customer not found"
        }), 404

    order = Orders(
        customer_id=data.get("customer_id"),
        order_date=data.get("order_date"),
        order_status=data.get("order_status"),
        product_name=data.get("product_name"),
        materials_fee=data.get("materials_fee"),
        labor_fee=data.get("labor_fee"),
        delivery_fee=data.get("delivery_fee"),
        amount_paid=data.get("amount_paid"),
        payment_method=data.get("payment_method")
        )

    updated = db.update_order(order_id, order)
    
    if not updated:
        return jsonify({
                "message": "Order not found",
        }), 404

    return jsonify({"message": "Order updated successfully."}), 200

# Delete order route
@app.route("/orders/<int:order_id>", methods=["DELETE"])
def delete_orders(order_id):

    deleted = db.delete_order(order_id)
    
    if deleted == 0:
           return jsonify({"message": "Order not found."}), 404
   
    return jsonify({"message": "Order deleted successfully."}), 200

# Search customers route

@app.route("/orders/search", methods=["GET"])
def search_orders():

    order = db.search_order(
        first_name=request.args.get("first_name"), 
        last_name=request.args.get("last_name"),
        phone=request.args.get("phone"),
        email=request.args.get("email")
        )
    
    if not order:
        return jsonify([]), 200
    
    return jsonify([dict(row) for row in order]), 200
    
print(app.url_map)


if __name__ == "__main__":
    app.run(debug=True)