import streamlit as st
import requests
import pandas as pd
from datetime import date

# Variable for API URL for convenience 
API_URL = "http://127.0.0.1:5000"

# Sets page title and icon
st.set_page_config(
    page_title="BizTrack",
    page_icon="🌳",
    layout="wide"
)

# Displays and centers title and description
st.markdown(
    "<h1 style='text-align: center;'>🌳 BizTrack</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align: center;'>Business Management System</p>",
    unsafe_allow_html=True
)

# Creates side navigation menu
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a page:",
    ["Overview", "Customers", "Orders"]
)

# Page navigation overview page application intorduction
if page == "Overview":
    st.header("Overview")
    st.subheader("Welcome to BizTrack!")

    st.write("""
        BizTrack is a business management application designed to help
        small woodworking and furniture restoration businesses organize
        customer information, manage orders, and track outstanding
        balances in one convenient location.
    """)

    st.divider()

    # Creates columns to enhance display
    col1, col2 = st.columns(2, border=True)

    with col1:
        st.subheader("👥 Customer Management")

        st.markdown("""
        - Add new customers.
        - Search existing customer records.
        - Update customer information.
        - Delete customer records.
        """)

    with col2:
        st.subheader("📦 Order Management")

        st.markdown("""
        - Create and manage customer orders.
        - Track order status.
        - Record materials, labor, and delivery fees.
        - Track payments and outstanding balances.
        - Automatically calculate order totals.
        """)

    st.divider()

    st.subheader("Getting Started")

    st.write("""
        Use the navigation menu to select Customers or Orders.
        To create a new order, ensure that the customer has been
        added to the system first.
    """)

# Customer options navigation
elif page == "Customers":
    st.header("Customers")

    # Creates customer options drop down menu
    customer_action = st.selectbox(
        "Select an action",
        ["Choose an option...","Search Customers", "Add Customer", "Delete Customer", "Edit Customer"],
        filter_mode=None
    )

    # Creates search customers form allowing the search to be executed
    # using either the enter key or the search button
    if customer_action == "Search Customers":
        with st.form("search_customer", enter_to_submit=True):
            search_parameter = st.text_input(
                "Enter search criteria (first name, last name, company, email, or phone number):"
            )
        
            submitted = st.form_submit_button("Search")

        # Search customers GET request
        if submitted:    

            # Actual GET request
            try:
                response = requests.get(f"{API_URL}/customers/search",
                                    params={"query": search_parameter.strip()},
                                    timeout=5
                                    )

                # If the request was successful, convert the JSON response into Python data
                if response.status_code == 200:
                    results = response.json()

                    # Display customer information in a table using Pandas by converting
                    # returned JSON data into dataframes to ease manipulation of the columns
                    if results:
                        df = pd.DataFrame(results).fillna("")
                        df = df[[
                            "customer_id",
                            "company",
                            "first_name",
                            "last_name",
                            "street_address",
                            "street_address_line_two",
                            "city",
                            "state",
                            "zip_code",
                            "phone",
                            "email"
                            ]]

                        # Rename customer columns for readability
                        df = df.rename(columns={
                            "customer_id" : "Cust ID",
                            "company" : "Company",
                            "first_name" : "First Name",
                            "last_name" : "Last Name",
                            "street_address" : "Address",
                            "street_address_line_two" : "Address Line 2",
                            "city" : "City",
                            "state" : "State",
                            "zip_code" : "Zip Code",
                            "phone" : "Phone Number",
                            "email" : "Email Address"
                            })
                                                
                        # Format customer Columns
                        st.dataframe(
                            df, 
                            hide_index=True, 
                            width="stretch",
                            column_config={
                                "Cust ID": st.column_config.NumberColumn(
                                    width="small"
                                ),
                                "Company": st.column_config.TextColumn(
                                    width="medium"
                                ),
                                "First Name": st.column_config.TextColumn(
                                    width="medium"
                                ),
                                "Last Name": st.column_config.TextColumn(
                                    width= "medium"
                                ),
                                "Address": st.column_config.TextColumn(
                                    width="medium"
                                ),
                                "Address 2": st.column_config.TextColumn(
                                    width="small"),
                                
                                "City": st.column_config.TextColumn(
                                    width="medium"),
                                
                                "State": st.column_config.TextColumn(
                                    width="small"),
                                
                                "Zip Code": st.column_config.TextColumn(
                                    width="small"),
                                
                                "Phone Number": st.column_config.TextColumn(
                                    width="medium"),
                                
                                "Email": st.column_config.TextColumn(
                                    width="large")
                            })


                    else:
                        st.info("No customers found.")

                else:
                    st.error(f"API returned status {response.status_code}: {response.text}")

            # Handles Flask errors
            except requests.exceptions.ConnectionError:
                st.error("Unable to connect Flask API")
            except requests.exceptions.Timeout:
                st.error("Request timed out.")
            except ValueError:
                st.error("API response was not valid JSON.")
            except Exception as e:
                st.error(f"An unexpected error has occurred: {e}.")

    # Add customer POST request
    if customer_action == "Add Customer":

        # Initialize the counter used to reset the edit order fields after a successful update
        if "add_customer_form" not in st.session_state:
            st.session_state.add_customer_form = 0

        # Preserve the sucess status accross reruns
        # Resets the status after dispalying message
        # to prevent repeated notifications
        if st.session_state.get("customer_added", False):
            st.success("Customer added successfully!")
            st.session_state.customer_added = False

        # Creates add customer form allowing for submission by either
        # the enter key or the save button
        with st.form(
            f"add_form_{st.session_state.add_customer_form}", 
            enter_to_submit=True,
            clear_on_submit=False
        ):

            st.subheader("Enter Customer Information")

            col1, col2 = st.columns(2)

            with col1:
                company = st.text_input(
                    "Company",
                    value=None,
                    placeholder="Enter company name"
                )
                
                first_name = st.text_input(
                    "First Name",
                    value=None,
                    placeholder="Enter first name"
                )

                last_name = st.text_input(
                    "Last Name",
                    value=None,
                    placeholder="Enter last name"
                )

                phone = st.text_input(
                    "Phone Number",
                    value=None,
                    placeholder="Enter phone number"
                )

                email = st.text_input(
                    "Email Address",
                    value=None,
                    placeholder="Enter email address")
            
            with col2:
                street_address = st.text_input(
                    "Address Line 1",
                    value=None,
                    placeholder="Enter address"
                )

                street_address_line_two = st.text_input(
                    "Address Line 2",
                    value=None,
                    placeholder="Enter address line 2"
                )

                city = st.text_input(
                    "City",
                    value=None,
                    placeholder="Enter city"
                )

                state = st.text_input(
                    "State",
                    value=None,
                    placeholder="Enter state"
                )

                zip_code = st.text_input(
                    "Zip Code",
                    value=None,
                    placeholder="Enter zip code"
                )
            
            submitted = st.form_submit_button("Save")

            # Verifed required field inputs
            if submitted:

                if not first_name or not first_name.strip() or not last_name or not last_name.strip():
                    st.error("First and last name are required")
                            
                elif not phone or not phone.strip():
                    st.error("Phone number is required")       
                            
                elif not email or not email.strip():
                    st.error("Email address is required")  

                # POST request
                else:
                    response = requests.post(
                        f"{API_URL}/customers",
                        json={
                            "company": company,
                            "first_name": first_name,
                            "last_name": last_name,
                            "phone": phone,
                            "email": email,
                            "street_address": street_address,
                            "street_address_line_two": street_address_line_two,
                            "city": city,
                            "state": state,
                            "zip_code": zip_code
                        }
                    ) 

                    # If the order was successfully created
                    # Flag the success message to display after the page reloads
                    # Increment the counter to generate new widget keys and clear the fields
                    if response.status_code == 201:
                        st.session_state.customer_added = True
                        st.session_state.add_customer_form += 1
                        st.rerun()

                    # Returns an error when request cannot be processed
                    elif response.status_code == 400:
                        st.error(response.json()["message"])
                    
                    else:
                        st.error(f"Error adding customer: {response.text}")
          
    # Delete customer
    if customer_action == "Delete Customer":

        st.subheader("Delete Customer")

        # Display the deletion confirmation after rerun.
        if st.session_state.get("customer_deleted", False):
            st.success("Customer deleted successfully!")
            st.session_state.customer_deleted = False

        chosen_customer = None

        # Get customer list for drop down menu
        response = requests.get(f"{API_URL}/customers/all")

        # If the request was successful, convert the JSON response into Python data
        if response.status_code == 200:
            customers = response.json()

            # Use a lambda function to display customer IDs first and last names
            # in a readable format while retaining the complete
            # customer dictionary
            if customers:
                chosen_customer = st.selectbox(
                    "Select Customer",
                    customers,
                    format_func=lambda customer: (
                        f"(ID: {customer['customer_id']})"
                        f"{customer['first_name']} {customer['last_name']} "
                    ),
                    index=None,
                    placeholder="Choose a customer"
                )

            else:
                st.info("No customers found.")

        else:
            st.error(f"Status Code: {response.status_code}")
            st.write(response.text)

        with st.form(
            "delete_customer",
            clear_on_submit=True,
            enter_to_submit=False,
            border=True
        ):

            # Creates confirm checkbox to prevent unwanted deletion       
            confirm_deletion = st.checkbox(
                "I confirm that I want to delete this customer."
            )

            submitted = st.form_submit_button("Delete Customer")

        # Verify required inputs
        if submitted:

            if chosen_customer is None:
                st.error("Please select a customer.")

            elif not confirm_deletion:
                st.warning("Please confirm the deletion.")

            else:
                customer_id = chosen_customer["customer_id"]

                # Actual DELETE request
                response = requests.delete(
                    f"{API_URL}/customers/{customer_id}"
                )

                # Flag the successful customer deletion and rerun the app to refresh the interface
                if response.status_code == 200:
                    st.session_state.customer_deleted = True
                    st.rerun()

                # Prevents deletion of a customer associated
                # with an existing order to preserve database
                # integrity
                elif response.status_code == 409:
                    st.warning(response.json()["message"])  

                else:
                    st.error(f"Error deleting customer: {response.text}")    

    #Edit customer PUT request
    if customer_action == "Edit Customer":                        
    
        st.subheader("Edit Customer")

        # Initializes edit customer counter
        if "edit_customer_counter" not in st.session_state:
            st.session_state.edit_customer_counter = 0

        # Display the update confirmation after rerun.
        if st.session_state.get("customer_updated", False):
            st.success("Customer updated successfully!")
            st.session_state.customer_updated = False

        chosen_customer = None

        # GET customer list request
        response = requests.get(f"{API_URL}/customers/all")

        # If the request was successful, convert the JSON response into Python data
        if response.status_code == 200:
            customers = response.json()

            # Use of lambda function to display customer ID and names
            if customers:
                chosen_customer = st.selectbox(
                    "Select Customer",
                    customers,
                    format_func=lambda customer: (
                        f"{customer['first_name']} {customer['last_name']} "
                        f"(ID: {customer['customer_id']})"
                ),
                index=None,
                placeholder="Choose a customer",
                key=f"edit_customer_select_{st.session_state.edit_customer_counter}"
                )
        
            else:
                st.info("No customers found.")
    
        else:
            st.error(f"Unable to retrieve customers. Status Code: {response.status_code}")
            st.write(response.text)

        if chosen_customer is not None:
            customer_id = chosen_customer["customer_id"]


            # Update customer form    
            with st.form(f"update_customer_{customer_id}", 
                        clear_on_submit=False,
                        enter_to_submit=False,
                        border=True):
                        
                st.subheader("Edit Customer Information")
                        
                col1, col2 = st.columns(2)
                        
                with col1:
                    company = st.text_input(
                        "Company",
                        value=chosen_customer["company"] or ""
                        )
                    first_name = st.text_input(
                        "First Name",
                        value=chosen_customer["first_name"])
                    last_name = st.text_input(
                        "Last Name",
                        value=chosen_customer["last_name"]
                        )
                    phone = st.text_input(
                        "Phone Number",
                        value=chosen_customer["phone"]
                        )
                    email = st.text_input(
                        "Email Address",
                        value=chosen_customer["email"]
                        )
                                    
                with col2:
                    street_address = st.text_input(
                        "Address Line 1",
                        value=chosen_customer["street_address"] or ""
                        )
                    street_address_line_two = st.text_input(
                        "Address Line 2",
                        value=chosen_customer["street_address_line_two"] or ""
                        )
                    city = st.text_input(
                        "City",
                        value=chosen_customer["city"] or ""
                        )
                    state = st.text_input(
                        "State",
                        value=chosen_customer["state"] or ""
                        )
                    zip_code = st.text_input("Zip Code",
                        value=chosen_customer["zip_code"] or ""
                        )
                                    
                    submitted = st.form_submit_button("Save")

            # Error handling for update customer
            if submitted:

                if not first_name or not first_name.strip() or not last_name or not last_name.strip():
                    st.error("First and last name are required")
                                            
                elif not phone or not phone.strip():
                    st.error("Phone number is required")       
                                            
                elif not email or not email.strip():
                    st.error("Email address is required")

                else:  
                    # Actual PUT request  
                    response = requests.put(
                        f"{API_URL}/customers/{customer_id}",
                        json={
                            "company": company,
                            "first_name": first_name,
                            "last_name": last_name,
                            "phone": phone,
                            "email": email,
                            "street_address": street_address,
                            "street_address_line_two": street_address_line_two,
                            "city": city,
                            "state": state,
                            "zip_code": zip_code
                        }
                    ) 
                    
                    # Trigger ValueError for incorrect phone or email formatting
                    if response.status_code == 400:
                        st.error(response.json()["message"])

                    # Flag the successful update and reset the edit customer fields
                    elif response.status_code == 200:
                        st.session_state.customer_updated = True
                        st.session_state.edit_customer_counter += 1
                        st.rerun()
            
                    else:
                        st.error(f"Error editing customer: {response.text}")            

# Begin operations for orders page
elif page == "Orders":
    st.header("Orders")

    # Creates drop down menu to order options
    customer_action = st.selectbox(
        "Select an action",
        ["Search Orders", "Add Order", "Delete Order", "Edit Order"],
        filter_mode=None,
        index=None,
        placeholder="Choose an option"
    )

    # Search orders operation
    if customer_action == "Search Orders":
        
        # Creates search order form
        with st.form("search_order", enter_to_submit=True):
            search_parameter = st.text_input(
                "Enter search criteria (product name, first name, last name, email, or phone number):" 
            )
        
            submitted = st.form_submit_button("Search")

        if submitted:    

            # GET request for order search
            try:
                response = requests.get(f"{API_URL}/orders/search",
                                    params={"query": search_parameter.strip()},
                                    timeout=5
                                    )
                # If the request was successful, convert the JSON response into Python data
                if response.status_code == 200:
                    results = response.json()

                    # Pandas to create and manipulate tables
                    if results:
                        df = pd.DataFrame(results).fillna("")
                        df = df[[
                            "order_status",
                            "order_id",
                            "order_date",
                            "customer_id",
                            "first_name",
                            "last_name",
                            "phone",
                            "email",
                            "product_name",
                            "materials_fee",
                            "labor_fee",
                            "delivery_fee",
                            "total",
                            "amount_paid",
                            "balance_due",
                            "payment_method",
                             "payment_date"
                        ]]

                        df = df.rename(columns={
                            "order_id": "Order ID",
                            "order_date": "Order Date",
                            "order_status": "Status",
                            "customer_id": "Customer ID",
                            "first_name": "First Name",
                            "last_name": "Last Name",
                            "phone": "Phone",
                            "email": "Email",
                            "product_name": "Product",
                            "materials_fee": "Materials",
                            "labor_fee": "Labor",
                            "delivery_fee": "Delivery",
                            "total": "Total",
                            "amount_paid": "Amount Paid",
                            "balance_due": "Balance Due",
                            "payment_method": "Method",
                            "payment_date": "Payment Date"
                        })
                        
                        st.dataframe(
                            df,
                            hide_index=True,
                            width="stretch",
                            column_config={
                                "Order ID": st.column_config.NumberColumn(
                                    width="small",
                                    format="%d"
                                ),
                                "Order Date": st.column_config.DateColumn(
                                    format="MM/DD/YYYY"
                                ),
                                "Status": st.column_config.TextColumn(
                                    width="small"
                                ),
                                "Product": st.column_config.TextColumn(
                                    width="medium"
                                ),
                                "Materials": st.column_config.NumberColumn(
                                    format="$%.2f"
                                ),
                                "Labor": st.column_config.NumberColumn(
                                    format="$%.2f"
                                ),
                                "Delivery": st.column_config.NumberColumn(
                                    format="$%.2f"
                                ),
                                "Total": st.column_config.NumberColumn(
                                    format="$%.2f"
                                ),
                                "Amount Paid": st.column_config.NumberColumn(
                                    format="$%.2f"
                                ),
                                "Payment Date": st.column_config.DateColumn(
                                    format="MM/DD/YYYY"
                                ),
                                "Balance Due": st.column_config.NumberColumn(
                                    format="$%.2f"
                                )
                            }
                        )
                    
                    else:
                        st.info("No orders found.")

                else:
                    st.error(f"API returned status {response.status_code}: {response.text}")

            except requests.exceptions.ConnectionError:
                st.error("Unable to connect Flask API")
            except requests.exceptions.Timeout:
                st.error("Request timed out.")
            except ValueError:
                st.error("API response was not valid JSON.")
            except Exception as e:
                st.error(f"An unexpected error has occurred: {e}.")

    # Add order
    if customer_action == "Add Order":   

        # Initializes add order counter
        if "add_order_form" not in st.session_state:
            st.session_state.add_order_form = 0

        # Display the add confirmation after rerun.
        if st.session_state.get("order_added", False):
            st.success("Order added successfully!")
            st.session_state.order_added = False
        
        chosen_customer = None

        # Retrieve customer list
        response = requests.get(f"{API_URL}/customers/all")

        # If the request was successful, convert the JSON response into Python data
        if response.status_code == 200:
            customers = response.json()

            
        else:
            st.error(f"Unable to retrieve customers. Status Code: {response.status_code}")
            st.write(response.text)                                                             
        
        # Used a container to allow calculations to be
        # updated as they are entered without requiring
        # the user to click save
        with st.container():

            st.subheader("Enter Order Information") 
        
            col_1, col_2 = st.columns(2)

            with col_1:

                # Get and display customer list
                if customers:
                    chosen_customer = st.selectbox(
                        "Select Customer",
                        customers,
                        format_func=lambda customer: (
                        f"{customer['first_name']} " 
                        F"{customer['last_name']} "
                        f"(ID: {customer['customer_id']})"
                    ),
                    index=None,
                    placeholder="Choose a customer"
                    )
            
                else:
                    customers = []
                    st.info("No customers found.")

                product_name = st.text_input(
                    "Product Name",
                    value=None,
                    placeholder="Enter product name"
                )
                materials_fee = st.number_input(
                    "Materials Fee",
                    min_value=0.0,
                    value=None,
                    placeholder="Enter materials fee",
                    format="%.2f",
                    key=f"materials_fee_{st.session_state.add_order_form}"
                )
            
                labor_fee = st.number_input(
                    "Labor Fee",
                    min_value=0.0,
                    value=None,
                    placeholder="Enter labor fee",
                    format="%.2f",
                    key=f"labor_fee_{st.session_state.add_order_form}"
                )
                            
                delivery_fee = st.number_input(
                    "Delivery Fee",
                    min_value=0.0,
                    value=None,
                    placeholder="Enter delivery fee",
                    format="%.2f",
                    key=f"delivery_fee_{st.session_state.add_order_form}"
                )

            with col_2:

                order_date = st.date_input(
                    "Order Date",
                    value=date.today(),
                    format="MM/DD/YYYY"
                )
                order_status = st.selectbox("Order Status",
                    ["In Progess", "Pending", "Completed"], 
                    index=None,
                    placeholder="Choose order status" 
                )
                amount_paid = st.number_input(
                    "Amount Paid",
                    min_value=0.0,
                    value=None,
                    placeholder="Enter amount paid",
                    format="%.2f",
                    key=f"amount_paid_{st.session_state.add_order_form}"
                )
                payment_date = st.date_input("Payment Date",
                    format="MM/DD/YYYY"
                )
                payment_method = st.selectbox(
                    "Payment Method",
                    ["Cash", "Check", "Card"],
                    index=None,
                    placeholder="Choose a payment method"
                )

            # Initialize variables
            materials_fee = materials_fee or 0.0
            labor_fee = labor_fee or 0.0
            delivery_fee = delivery_fee or 0.0
            amount_paid = amount_paid or 0.0

            # Calculate total and amount due
            total = materials_fee + labor_fee + delivery_fee
            balance_due = total - amount_paid

            # Display total and amount due
            total_col, balance_col = st.columns(2)

            # Display the calculated total and balance due using 
            #st.metric to provide easy to read summary
            with total_col:
                st.metric("Total", f"${total:,.2f}")
            
            with balance_col:
                st.metric("Balance Due", f"${balance_due:.2f}")
            
            submitted = st.button("Save")

            if submitted:

                if not chosen_customer:
                    st.error("Please select a customer")

                else:
                    # Actual POST request
                    response = requests.post(
                        f"{API_URL}/orders",
                        json={
                            "customer_id": chosen_customer["customer_id"],
                            "order_date": str(order_date),
                            "order_status": order_status,
                            "product_name": product_name,
                            "materials_fee": materials_fee,
                            "labor_fee": labor_fee,
                            "delivery_fee": delivery_fee,
                            "amount_paid": amount_paid,
                            "payment_method": payment_method
            
                        }
                    ) 
                    # Display a success message and reset the input fields after creating an order
                    if response.status_code == 201:
                        st.session_state.order_added = True
                        st.session_state.add_order_form += 1
                        st.rerun()

                    # Returns an error when request cannot be processed
                    elif response.status_code == 400:
                        st.error(response.json()["message"])
                    
                    else:
                        st.error(f"Error adding order: {response.text}")

    # Delete order
    if customer_action == "Delete Order":                        

        st.subheader("Delete Order")

        # Display the deletion confirmation after rerun.
        if st.session_state.get("order_deleted", False):
            st.success("Order deleted successfully!")
            st.session_state.order_deleted = False
            chosen_customer = None

        chosen_order = None

        # GET list of all orders
        response = requests.get(f"{API_URL}/orders/all")

        # If the request was successful, convert the JSON response into Python data
        if response.status_code == 200:
            orders = response.json()

            # Used lambda function to display order is and names
            if orders:
                chosen_order = st.selectbox(
                    "Select Order",
                    orders,
                    format_func=lambda order: (
                        f"(ID: {order['order_id']})"
                        f"{order['first_name']} {order['last_name']} "
                        f"{order['product_name']}"
                    ),
                    index=None,
                    placeholder="Choose an order"
                )

            else:
                st.info("No orders found.")

        else:
            st.error(f"Status Code: {response.status_code}")
            st.write(response.text)

        with st.form(
            "delete_order",
            clear_on_submit=True,
            enter_to_submit=False,
            border=True
        ):

            # Confirm to prevent unwanted deletion       
            confirm_deletion = st.checkbox(
                "I confirm that I want to delete this order."
            )

            submitted = st.form_submit_button("Delete Order")

        # Verifiy required inputs
        if submitted:

            if chosen_order is None:
                st.error("Please select an order.")

            elif not confirm_deletion:
                st.warning("Please confirm the deletion.")

            else:
                order_id = chosen_order["order_id"]

                # Actual Delete request
                response = requests.delete(
                    f"{API_URL}/orders/{order_id}"
                )

                # Flag the successful delete and rerun to refresh interface
                if response.status_code == 200:
                    st.session_state.order_deleted = True
                    st.rerun()

                else:
                    st.error(f"Error deleting order: {response.text}") 

    # Edit order action
    if customer_action == "Edit Order":

        st.subheader("Edit Order")

        # Initialize edit order form counter
        if "update_order_form" not in st.session_state:
            st.session_state.update_order_form = 0

        # Display the updated confirmation after rerun.
        if st.session_state.get("order_updated", False):
            st.success("Order updated successfully!")
            st.session_state.order_updated = False
            chosen_customer = None
                    
        
        chosen_order = None
        
        # GET all orders
        response = requests.get(f"{API_URL}/orders/all")

        # If the request was successful, convert the JSON response into Python data
        if response.status_code == 200:
            orders = response.json()
        
            # Creates drop down and uses lambda function to display only necessary info
            if orders:
                chosen_order = st.selectbox(
                    "Select Order",
                    orders,
                    format_func=lambda order: (
                        f"(ID: {order['order_id']})"
                        f"{order['first_name']} {order['last_name']} "
                        f"{order['product_name']}"
                    ),
                    index=None,
                    placeholder="Choose an order"
                )
        
            else:
                st.info("No orders found.")
        
        else:
            st.error(f"Status Code: {response.status_code}")
            st.write(response.text)
        
        if chosen_order is not None:

            order_id = chosen_order["order_id"]    

            # GET all customer to retrive customer list
            response = requests.get(f"{API_URL}/customers/all")

            # If the request was successful, convert the JSON response into Python data
            if response.status_code == 200:
                customers = response.json()

            else:
                customers = []
                st.error("Unable to retrieve customers. ")

            customer_index = next(
                (i for i, customer in enumerate(customers)
                if customer["customer_id"] == chosen_order["customer_id"]),
                None
            )

            
            # Creates container to update order
            with st.container():
            
                st.subheader("Update Order Information") 
                
                col_1, col_2 = st.columns(2)
                
                with col_1:
    
                    # Get and display customer list
                    if customers:
                        chosen_customer = st.selectbox(
                            "Select Customer",
                            customers,
                            format_func=lambda customer: (
                            f"{customer['first_name']} " 
                            F"{customer['last_name']} "
                            f"(ID: {customer['customer_id']})"
                        ),
                        index=customer_index,
                        placeholder="Choose a customer"
                        )
                
                    else:
                        customers = []
                        st.info("No customers found.")
    
                    product_name = st.text_input(
                        "Product Name",
                        value=chosen_order["product_name"],
                        placeholder="Enter product name"
                    )
                    materials_fee = st.number_input(
                        "Materials Fee",
                        min_value=0.0,
                        value=float(chosen_order["materials_fee"] or 0.0),
                        placeholder="Enter materials fee",
                        format="%.2f",
                        key=f"materials_fee_{order_id}_{st.session_state.update_order_form}"
                    )
                
                    labor_fee = st.number_input(
                        "Labor Fee",
                        min_value=0.0,
                        value=float(chosen_order["labor_fee"] or 0.0),
                        placeholder="Enter labor fee",
                        format="%.2f",
                        key=f"labor_fee_{order_id}_{st.session_state.update_order_form}"
                    )
                                
                    delivery_fee = st.number_input(
                        "Delivery Fee",
                        min_value=0.0,
                        value=float(chosen_order["delivery_fee"] or 0.0),
                        placeholder="Enter delivery fee",
                        format="%.2f",
                        key=f"delivery_fee_{order_id}_{st.session_state.update_order_form}"
                    )
    
                with col_2:
    
                    order_date = st.date_input(
                        "Order Date",
                        value=date.fromisoformat(chosen_order["order_date"]),
                        format="MM/DD/YYYY"
                    )
                    status_options = ["In Progress", "Pending", "Completed"]

                    order_status = st.selectbox(
                        "Order Status",
                        status_options,
                        index=status_options.index(chosen_order["order_status"])
                        if chosen_order["order_status"] in status_options else None,
                        placeholder="Choose order status"
                    )
                    amount_paid = st.number_input(
                        "Amount Paid",
                        min_value=0.0,
                        value=float(chosen_order["amount_paid"] or 0.0),
                        placeholder="Enter amount paid",
                        format="%.2f",
                        key=f"amount_paid_{order_id}_{st.session_state.update_order_form}"
                    )
                    payment_date = st.date_input(
                        "Payment Date",
                        value=date.fromisoformat(chosen_order["payment_date"])
                        if chosen_order.get("payment_date") else None,
                        format="MM/DD/YYYY"
                    )
                    payment_options = ["Cash", "Check", "Card"]

                    payment_method = st.selectbox(
                        "Payment Method",
                        payment_options,
                        index=payment_options.index(chosen_order["payment_method"])
                        if chosen_order["payment_method"] in payment_options else None,
                        placeholder="Choose a payment method"
                    )

                # Initilize variables
                materials_fee = materials_fee or 0.0
                labor_fee = labor_fee or 0.0
                delivery_fee = delivery_fee or 0.0
                amount_paid = amount_paid or 0.0
        
                # Calculate total and amount due
                total = materials_fee + labor_fee + delivery_fee
                balance_due = total - amount_paid
        
                # Display total and amount due
                total_col, balance_col = st.columns(2)

                # Used st.metric to display total and balance due
                with total_col:
                    st.metric("Total", f"${total:,.2f}")
                    
                with balance_col:
                    st.metric("Balance Due", f"${balance_due:.2f}")
                    
                submitted = st.button("Save")
        
                if submitted:
        
                    if not chosen_customer:
                        st.error("Please select a customer")
        
                    else:
                        # Actual PUT request to save order information
                        response = requests.put(
                            f"{API_URL}/orders/{order_id}",
                            json={
                                "customer_id": chosen_customer["customer_id"],
                                "order_date": str(order_date),
                                "order_status": order_status,
                                "product_name": product_name,
                                "materials_fee": materials_fee,
                                "labor_fee": labor_fee,
                                "delivery_fee": delivery_fee,
                                "amount_paid": amount_paid,
                                "payment_date": payment_date.isoformat() if payment_date else None,
                                "payment_method": payment_method
                                
                    
                            }
                        ) 

                        # Flag the successful update and reset the edit order fields
                        if response.status_code == 200:
                            st.session_state.order_updated = True
                            st.session_state.update_order_form += 1
                            st.rerun()
        
                        elif response.status_code == 400:
                            st.error(response.json()["message"])
                            
                        else:
                            st.error(f"Error updating order: {response.text}")
        

                

            