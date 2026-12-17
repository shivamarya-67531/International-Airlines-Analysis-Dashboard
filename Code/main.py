import pandas as pd
import numpy as np

df1 = pd.read_csv("airlines.csv")
df2 = pd.read_csv("airports.csv")
df3 = pd.read_csv("bookings.csv")
df4 = pd.read_csv("customers.csv")
df5 = pd.read_csv("flight_operations.csv")
df6 = pd.read_csv("payments.csv")
df7 = pd.read_csv("flights.csv")


# Cleaning df1 (airlines.csv)
# print(df1.isna().sum())
# print(df1.drop_duplicates())
# df1["airline_code"] = df1["airline_code"].str.strip()
# df1["airline_name"] = df1["airline_name"].str.strip()
# print(df1.head())

# Write cleaned csv file
# df1.to_csv("clean_airlines.csv", index = False)


# Cleaning df2 (airports.csv)
# print(df2.describe())
# print(df2.isna().sum())
# print(df2.drop_duplicates())
# df2["airport_code"] = df2["airport_code"].str.strip()
# df2["airport_location"] = df2["airport_location"].str.strip()
# df2["airport_country"] = df2["airport_country"].str.strip()
# print(df2.head())

# Write cleaned csv file
# df2.to_csv("clean_airports.csv", index = False)


# Cleaning df3 (bookings.csv)
# print(df3.info())
# print(df3.isna().sum())
# print(df3.drop_duplicates())
# df3["booking_id"] = df3["booking_id"].str.strip()
# df3["pnr_code"] = df3["pnr_code"].str.strip()
# df3["customer_id"] = df3["customer_id"].str.strip()
# df3["flight_number"] = df3["flight_number"].str.strip()
# df3["booking_datetime_utc"] = df3["booking_datetime_utc"].str.strip()
# df3["travel_class"] = df3["travel_class"].str.strip()
# df3["booking_status"] = df3["booking_status"].str.strip()
# df3["booking_channel"] = df3["booking_channel"].str.strip()
# print(df3.head())

# Write cleaned csv file
# df3.to_csv("clean_bookings.csv", index = False)


# Cleaning df4 (customers.csv)
# print(df4.info())
# print(df4.isna().sum())
# df4["frequent_flyer_tier"] = df4["frequent_flyer_tier"].fillna("Not Frequent Flyer")
# print(df4.head())
# print(df4.isna().sum())
# print(df4.drop_duplicates())
# df4["customer_id"] = df4["customer_id"].str.strip()
# df4["gender"] = df4["gender"].str.strip()
# df4["nationality"] = df4["nationality"].str.strip()
# df4["nationality_code"] = df4["nationality_code"].str.strip()
# df4["frequent_flyer_tier"] = df4["frequent_flyer_tier"].str.strip()
# print(df4.head())

# Write cleaned csv file
# df4.to_csv("clean_customers.csv", index = False)


# Cleaning df5 (flight_operations.csv)
# print(df5.head())
# print(df5.info())
# print(df5.isna().sum())
# print(df5.drop_duplicates())
# df5["booking_id"] = df5["booking_id"].str.strip()
# df5["onboarding_datetime_utc"] = df5["onboarding_datetime_utc"].str.strip()
# df5["destination_datetime_utc"] = df5["destination_datetime_utc"].str.strip()
# df5["flight_status"] = df5["flight_status"].str.strip()
# print(df5.head())

# Write cleaned csv file
# df5.to_csv("clean_flight_operations.csv", index = False)


# Cleaning df6 (payments.csv)
# print(df6.head())
# print(df6.info())
# print(df6.isna().sum())
# print(df6.drop_duplicates())
# df6["booking_id"] = df6["booking_id"].str.strip()
# df6["payment_method"] = df6["payment_method"].str.strip()
# print(df6.head())

# Write cleaned csv file
# df6.to_csv("clean_payments.csv", index = False)


# Cleaning df7 (flights.csv)

# print(df7.head())
# print(df7.info())
# print(df7.isna().sum())
# print(df7.drop_duplicates())
# df7["flight_number"] = df7["flight_number"].str.strip()
# df7["airline_code"] = df7["airline_code"].str.strip()
# df7["onboarding_airport_code"] = df7["onboarding_airport_code"].str.strip()
# df7["destination_airport_code"] = df7["destination_airport_code"].str.strip()
# print(df7.head())

# Write cleaned csv file
# df7.to_csv("clean_flights.csv", index = False)