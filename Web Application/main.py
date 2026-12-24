import streamlit as st

st.title("International Airlines")

st.sidebar.subheader("Upload Passenger Details")

st.sidebar.text_input("Enter your Boarding_Name")

st.sidebar.text_input("Enter your Flight_Number")

st.sidebar.selectbox("Select your Boarding_Country", ['Netherlands (AMS)','UAE (AUH)','Thailand (BKK)','India (BLR)','India (BOM)','France (CDG)','South Africa (CPT)','India (DEL)','Qatar (DOH)','UAE (DXB)','Italy (FCO)','Germany (FRA)','Brazil (GRU)','Hong Kong (HKG)','South Korea (ICN)','Turkey (IST)','USA (JFK)'
,'South Africa (JNB)','Malaysia (KUL)','USA (LAX)','UK (LHR)','Spain (MAD)','Australia (MEL)','Mexico (MEX)','Japan (NRT)','USA (ORD)','Singapore (SIN)','Australia (SYD)','Canada (YYZ)'])

st.sidebar.selectbox("Select your Airline", ['American Airlines','Air France','Air India','British Airways','Cathay Pacific','Delta Air Lines','Emirates','Etihad Airways','Japan Airlines','KLM','Lufthansa','Malaysia Airlines','Qantas','Qatar Airways','Singapore Airlines','Thai Airways','Turkish Airlines','United Airlines'])
