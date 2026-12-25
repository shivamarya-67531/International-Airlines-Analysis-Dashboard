import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Side Bar
st.sidebar.image("https://www.aviationbusinessme.com/cloud/2021/07/26/Indira-Gandhi-International-Airport.jpg", width=200)
sidebar = st.sidebar.subheader("Enter Passenger's Detail")

name = st.sidebar.text_input("Enter your Boarding_Name")

cus_id = st.sidebar.text_input("Enter your Customer Id")

book_id = st.sidebar.text_input("Enter your Booking Id")

flight_number = st.sidebar.text_input("Enter your Flight_Number")

boar_country = st.sidebar.selectbox("Select your Boarding_Country", ['Netherlands (AMS)','UAE (AUH)','Thailand (BKK)','India (BLR)','India (BOM)','France (CDG)','South Africa (CPT)','India (DEL)','Qatar (DOH)','UAE (DXB)','Italy (FCO)','Germany (FRA)','Brazil (GRU)','Hong Kong (HKG)','South Korea (ICN)','Turkey (IST)','USA (JFK)'
,'South Africa (JNB)','Malaysia (KUL)','USA (LAX)','UK (LHR)','Spain (MAD)','Australia (MEL)','Mexico (MEX)','Japan (NRT)','USA (ORD)','Singapore (SIN)','Australia (SYD)','Canada (YYZ)'], placeholder="select boarding country")

des_country = st.sidebar.selectbox("Select your Destination_Country", ['Netherlands (AMS)','UAE (AUH)','Thailand (BKK)','India (BLR)','India (BOM)','France (CDG)','South Africa (CPT)','India (DEL)','Qatar (DOH)','UAE (DXB)','Italy (FCO)','Germany (FRA)','Brazil (GRU)','Hong Kong (HKG)','South Korea (ICN)','Turkey (IST)','USA (JFK)'
,'South Africa (JNB)','Malaysia (KUL)','USA (LAX)','UK (LHR)','Spain (MAD)','Australia (MEL)','Mexico (MEX)','Japan (NRT)','USA (ORD)','Singapore (SIN)','Australia (SYD)','Canada (YYZ)'], placeholder="select destination country")

airline = st.sidebar.selectbox("Select your Airline", ['American Airlines','Air France','Air India','British Airways','Cathay Pacific','Delta Air Lines','Emirates','Etihad Airways','Japan Airlines','KLM','Lufthansa','Malaysia Airlines','Qantas','Qatar Airways','Singapore Airlines','Thai Airways','Turkish Airlines','United Airlines'], placeholder="select airlines")

travel_class = st.sidebar.selectbox("Select your Travel Class", ["Business", "Economy", "First", "Premium Economy"], placeholder="select travel class")

file = st.sidebar.file_uploader("Upload your file", type=["csv", "csv"])

submit = st.sidebar.button("Submit")

if name:
    if cus_id:
        if book_id:
            if flight_number:
                if boar_country:
                    if des_country:
                        if airline:
                            if travel_class:
                                if file:
                                    if submit:
                                        st.success(f"Welcome {name}!, Thanks for providing your Boarding details, Your Fight Details are ready, Thanks for Visiting us, have a great Journey!!")


# Main/Middle Information Page

# Page Configuration
st.set_page_config(
    page_title="International Airlines",
    page_icon="✈️",
    layout="centered"
)

st.markdown("""
<div class="main-title">
    ✈️ INTERNATIONAL AIRLINES
</div>

<div class="subtitle">
    Connecting Destinations | Smarter Flight Operations |
    Seamless Travel Experiences
</div>
""", unsafe_allow_html=True)

if submit:
    df = pd.read_csv("clean_flight_operations.csv")

    col1, col2 = st.columns(2)

    with col1:
        result = df[
            df["booking_id"].astype(str).str.strip().str.upper()
            == book_id.strip().upper()
        ]
        if not result.empty:
            
            # Get Onboarding Date & Time
            onboarding_datetime = result.iloc[0]["onboarding_datetime_utc"]
            
            st.metric(
                label="Onboarding Date & Time",
                value=str(onboarding_datetime)
            )
            
        else:
            st.error("Booking ID Not Found!")

        with col2:
                result = df[
                    df["booking_id"].astype(str).str.strip().str.upper()
                    == book_id.strip().upper()
                ]
                if not result.empty:
                    
                    # Get Onboarding Date & Time
                    destination_datetime = result.iloc[0]["destination_datetime_utc"]
                    
                    st.metric(
                        label="Destination Date & Time",
                        value=str(destination_datetime)
                    )
                    
                else:
                    st.error("Booking ID Not Found!")

        
    col3, col4 = st.columns(2)
        
    with col3:
        result = df[
            df["booking_id"].astype(str).str.strip().str.upper()
                == book_id.strip().upper()
                ]
        if not result.empty:
                    
            # Get Onboarding Date & Time
            flight_status = result.iloc[0]["flight_status"]
                    
            st.metric(
                label="Flight Status",
                value=str(flight_status)
                )
                    
        else:
            st.error("Booking ID Not Found!")
        
        with col4:
            result = df[
                df["booking_id"].astype(str).str.strip().str.upper()
                    == book_id.strip().upper()
                    ]
            if not result.empty:
                            
                # Get Onboarding Date & Time
                delay_minutes = result.iloc[0]["delay_minutes"]
                            
                st.metric(
                label="Flight Delays (in minutes)",
                value=str(delay_minutes)
                )
                            
            else:
                st.error("Booking ID Not Found!")

st.set_page_config()

st.markdown("""
<style>

/* Background Image */
.stApp {
    background:
        linear-gradient(
            rgba(10, 25, 47, 0.65),
            rgba(10, 25, 47, 0.65)
        ),
        url("https://images.unsplash.com/photo-1436491865332-7a61a109cc05");

    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

/* Heading */
.main-title {
    color: white;
    font-size: 40px;
    font-weight: 800;
    text-align: center;
}

/* Subtitle */
.subtitle {
    color: white;
    font-size: 17px;
    text-align: center;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>

/* Sidebar Background */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #0B1F3A,
        #12345A,
        #1E3A5F
    );
}

/* Sidebar Text */
[data-testid="stSidebar"] * {
    color: white;
}

/* Sidebar Image */
[data-testid="stSidebar"] img {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>

/* Existing Streamlit Columns */
div[data-testid="stHorizontalBlock"] > div[data-testid="column"] {
    background: linear-gradient(135deg, #12345A, #2563A6);
    border-radius: 14px;
    padding: 18px;
    border: 1px solid #4A90D9;
    box-shadow: 0 4px 12px rgba(0,0,0,0.12);
}

/* Text inside columns */
div[data-testid="stHorizontalBlock"] > div[data-testid="column"] p {
    color: white;
}

/* Metric Labels */
div[data-testid="stMetricLabel"] {
    color: #B9DFFF !important;
}

/* Metric Values */
div[data-testid="stMetricValue"] {
    color: white !important;
}

/* Metric Delta */
div[data-testid="stMetricDelta"] {
    color: #7CFFCB !important;
}

</style>
""", unsafe_allow_html=True)