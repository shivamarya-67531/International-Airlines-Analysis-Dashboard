USE international_airlines;

# Q1. Display all records from the customers table.
SELECT * FROM clean_customers;

# Q2. Display only customer ID and nationality.
SELECT customer_id, nationality FROM clean_customers;

# Q3. Display customer ID, age and gender.
SELECT customer_id, age, gender FROM clean_customers;

# Q4. Find all unique nationalities of customers.
SELECT DISTINCT nationality FROM clean_customers;

# Q5. Find all unique frequent flyer tiers.
SELECT DISTINCT frequent_flyer_tier FROM clean_customers;