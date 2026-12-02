import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:5000"

st.set_page_config(
    page_title="BizTrack",
    page_icon="🌳",
    layout="wide"
)

st.title("BizTrack")
st.caption("Business Management System")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a page:",
    ["Overview", "Customers", "Orders"]
)

# Page navigation
if page == "Overview":
    st.header("Overview")
    st.write("Welcome to BizTrack!")

elif page == "Customers":
    st.header("Customers")

    customer_action = st.selectbox(
        "Select an action",
        ["Choose an option...","Search Customers", "Add Customer", "Delete Customer", "Edit Customer"],
        filter_mode=None
    )
    
    if customer_action == "Search Customers":
        search_parameter = st.text_input(
            "Enter a first name, last name, company, email, or phone number to search:"
        )
        
        if st.button("Search"):
            
            try:
                response = requests.get(f"{API_URL}/customers/search",
                                    params={"query": search_parameter.strip()},
                                    timeout=5
                                    )
               
                if response.status_code == 200:
                    results = response.json()
                    
                    if results:
                        st.dataframe(pd.DataFrame(results))

                    else:
                        st.info("No customers found.")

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

    if customer_action == "Add Customer":
        
        with st.form("add_form", enter_to_submit=True):

            st.subheader("Enter Customer Information")

            col1, col2 = st.columns(2)

            with col1:
                company = st.text_input("Company")
                first_name = st.text_input("First Name")
                last_name = st.text_input("Last Name")
                phone = st.text_input("Phone Number")
                email = st.text_input("Email Address")
            
            with col2:
                street_address = st.text_input("Address Line 1")
                street_address_line_two = st.text_input("Address Line 2")
                city = st.text_input("City")
                state = st.text_input("State")
                zip_code = st.text_input("Zip Code")
            
            submitted = st.form_submit_button("Save")

            if submitted:
                
                if not first_name.strip() or not last_name.strip():
                    st.error("First and last name are required")
                            
                elif not phone.strip():
                    st.error("Phone number is required")    
                            
                elif not email.strip():
                    st.error("Email address is required")  
            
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

                    if response.status_code in (200, 201):
                        st.success("Customer added successfully!")

                    else:
                        st.error(f"Error adding customer: {response.text}")
          

    if customer_action == "Delete Customer":                        

        st.subheader("Delete Customer")

        chosen_customer = None

        response = requests.get(f"{API_URL}/customers/all")

        if response.status_code == 200:
            customers = response.json()

            if customers:
                chosen_customer = st.selectbox(
                    "Select Customer",
                    customers,
                    format_func=lambda customer: (
                        f"{customer['first_name']} {customer['last_name']} "
                        f"(ID: {customer['customer_id']})"
                    ),
                    index=None,
                    placeholder="Choose a customer"
                )

            else:
                st.info("No customers found.")

        else:
            st.error(f"Status Code: {response.status_code}")
            st.write(response.text)

        confirm_deletion = st.checkbox("I confirm that I want to delete this customer.")

        if st.button("Delete Customer"):

            if chosen_customer is None:
                st.error("Please select a customer.")

            elif not confirm_deletion:
                st.warning("Please confirm the deletion.")

            else:
                customer_id = chosen_customer["customer_id"]

                response = requests.delete(
                    f"{API_URL}/customers/{customer_id}"
                )

                if response.status_code == 200:
                    st.success("Customer deleted successfully!")
                    st.rerun()

                else:
                    st.error(f"Error deleting customer: {response.text}")    

    if customer_action == "Edit Customer":                        
    
        st.subheader("Edit Customer")
    
        chosen_customer = None
    
        response = requests.get(f"{API_URL}/customers/all")
    
        if response.status_code == 200:
            customers = response.json()
 
            if customers:
                chosen_customer = st.selectbox(
                    "Select Customer",
                    customers,
                    format_func=lambda customer: (
                        f"{customer['first_name']} {customer['last_name']} "
                        f"(ID: {customer['customer_id']})"
                ),
                index=None,
                placeholder="Choose a customer"
                )
        
            else:
                st.info("No customers found.")
    
        else:
            st.error(f"Unable to retrieve customers. Status Code: {response.status_code}")
            st.write(response.text)

        if chosen_customer is not None:
            customer_id = chosen_customer["customer_id"]
                
            with st.form(f"update_customer_{customer_id}", enter_to_submit=True):
                        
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

            if submitted:

                if not all([first_name, last_name, phone, email]):
                    st.error("Please complete all required fields.")

                else:    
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
        
                    if response.status_code in (200, 201):
                        st.success("Customer edited successfully!")
            
                    else:
                        st.error(f"Error editing customer: {response.text}")            






