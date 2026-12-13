# BizTrack

## Application Description

BizTrack is a business management system designed for small woodworking and furniture restoration businesses. It allows users to manage customer information and orders through a web-based interface.

## Developer

Stephanie Brainard | Strayer University | CIS 375 Course Project

## Technologies Used

- Python 3.13
- SQLite
- Flask
- Streamlit
- Pandas
- Requests

## Application Features

- Add, search, edit, and delete customers
- Add, search, edit, and delete orders
- Automatic order total and balance calculations
- Input validation
- Error handling
- Web-based user interface

## Application Screenshots

### Overview

The main interface provides an overview of BizTrack's functionality
and navigation options.

![BizTrack Overview](screenshots/overview.png)

<details>
<summary><strong>Customer Management</strong></summary>

### Search Customers

Search customer records using names, company information,
email addresses, or phone numbers.

![Search Customers](screenshots/search_customers.png)

### Add Customer

Create customer records with contact and address information.

![Add Customer](screenshots/add_customer.png)

### Edit Customer

Retrieve and update existing customer information through
automatically populated fields.

![Edit Customer](screenshots/edit_customer.png)

### Delete Customer

Remove customer records with a confirmation requirement to
prevent accidental deletion.

![Delete Customer](screenshots/delete_customer.png)

</details>

<details>
<summary><strong>Order Management</strong></summary>

### Search Orders

Retrieve order details alongside associated customer information,
payment records, and outstanding balances.

![Search Orders](screenshots/search_orders.png)

### Add Order

Create orders with automatic calculations for materials,
labor, delivery fees, and remaining balances.

![Add Order](screenshots/add_order.png)

### Edit Order

Update existing orders, payment information, and order status
with automatic recalculation of financial totals.

![Edit Order](screenshots/edit_order.png)

</details>

<details>
<summary><strong>Data Integrity and Error Handling</strong></summary>

### Customer Deletion Protection

BizTrack prevents the deletion of customers with existing orders
to maintain referential integrity and preserve associated order
records.

![Customer Deletion Validation](screenshots/validation.png)

</details>

## Installation

Install Python 3.13

Install the required dependencies: 

```bash
pip install -r requirements.txt
```

## Running the Application

Open two separate terminals in the project directory.

### Start the Flask API

```bash
python -m app.routes.routes
```

### Start the Streamlit Interface

```bash
python -m streamlit run app/interface/streamlit_app.py
```

Open the following link in your browser:

http://localhost:8501

## Future Enhancements

- Authentication
- Inventory management
- Quote generation
- Invoice generation
- Reporting