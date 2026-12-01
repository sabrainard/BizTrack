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
        "Choose an option",
        ["Search Customers", "Add Customer", "Delete Customer", "Update Customer"],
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
        with st.form("add_form"):

            st.subheader("Customer Information")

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
                reponse = requests.post(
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
                st.write("Customer Added")

elif page == "Orders":
    st.header("Orders")

    try:
        response = requests.get(f"{API_URL}/orders")
    
        if response.status_code == 200:
            orders = response.json()
    
            if orders:
                st.dataframe(
                    orders,
                    use_container_width=True
                )
    
            else:
                st.info("No orders found.")
    
    except requests.exceptions.ConnectionError:
        st.error("Unable to connect Flask API")





