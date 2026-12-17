USE international_airlines;

# Q6. Find customers whose nationality is India.
SELECT * FROM clean_customers WHERE nationality = "India";

# Q7. Find customers whose age is greater than 40.
SELECT * FROM clean_customers WHERE age > 40;

# Q8. Find customers whose age is between 25 and 35.
SELECT * FROM clean_customers WHERE age BETWEEN 25 AND 35;

# Q9. Find customers from India whose age is above 30.
SELECT * FROM clean_customers WHERE nationality = "India" AND age > 30;

# Q10. Find customers from India or Germany.
SELECT * FROM clean_customers WHERE nationality = "India" OR nationality = "Germany";

# Q11. Find customers who are not from India.
SELECT * FROM clean_customers WHERE nationality <> "India";