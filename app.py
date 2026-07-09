import streamlit as st
import requests
import pandas as pd
API_URL = "http://127.0.0.1:8000"
st.title("Property Rental Management System")
menu = st.sidebar.selectbox(
    "Select Operation",
    [
        "View Properties",
        "Add Property",
        "Update Property",
        "Delete Property"
    ]
)

# View Properties

if menu == "View Properties":
    st.subheader("Available Properties")
    response = requests.get(
        f"{API_URL}/properties"
    )
    if response.status_code == 200:
        data = response.json()
        if data:
            df = pd.DataFrame(data)
            st.dataframe(df)
        else:
            st.info("No properties available")

# Add Property

elif menu == "Add Property":
    st.subheader("Add New Property")
    property_id = st.number_input(
        "Property ID",
        min_value=1
    )
    property_name = st.text_input(
        "Property Name"
    )
    location = st.text_input(
        "Location"
    )
    rent = st.number_input(
        "Monthly Rent",
        min_value=0.0
    )
    owner_name = st.text_input(
        "Owner Name"
    )
    status = st.selectbox(
        "Status",
        ["Available", "Occupied"]
    )
    if st.button("Add Property"):
        data = {
            "id": int(property_id),
            "property_name": property_name,
            "location": location,
            "rent": rent,
            "owner_name": owner_name,
            "status": status
        }
        response = requests.post(
            f"{API_URL}/properties",
            json=data
        )
        st.success(
            response.json()["message"]
        )

# Update Property

elif menu == "Update Property":
    st.subheader("Update Property")
    property_id = st.number_input(
        "Property ID",
        min_value=1
    )
    property_name = st.text_input(
        "Property Name"
    )
    location = st.text_input(
        "Location"
    )
    rent = st.number_input(
        "Monthly Rent",
        min_value=0.0
    )
    owner_name = st.text_input(
        "Owner Name"
    )
    status = st.selectbox(
        "Status",
        ["Available", "Occupied"]
    )
    if st.button("Update Property"):
        data = {
            "id": int(property_id),
            "property_name": property_name,
            "location": location,
            "rent": rent,
            "owner_name": owner_name,
            "status": status
        }
        response = requests.put(
            f"{API_URL}/properties/{property_id}",
            json=data
        )
        st.success(
            response.json()["message"]
        )

# Delete Property

elif menu == "Delete Property":
    st.subheader("Delete Property")
    property_id = st.number_input(
        "Property ID",
        min_value=1
    )
    if st.button("Delete Property"):
        response = requests.delete(
            f"{API_URL}/properties/{property_id}"
        )
        st.success(
            response.json()["message"]
        )