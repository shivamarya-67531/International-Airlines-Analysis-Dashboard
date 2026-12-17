USE international_airlines;

# Q28. Find customers from India, Germany, France and Singapore.
SELECT * FROM clean_customers
WHERE nationality IN ("India", "Germany", "France", "Singapore");

# Q29. Find bookings with ticket prices between $500 and $2,000.
SELECT * FROM clean_payments
WHERE ticket_price_usd BETWEEN 500 AND 2000;

# Q30. Categorise customers based on their age.
SELECT customer_id, age,
CASE
	WHEN age < 18 THEN "Kid"
    WHEN age BETWEEN 18 AND 50 THEN "Young"
    ELSE "Senior"
END AS age_category
FROM clean_customers;

# Q31. Categorise ticket prices.
SELECT booking_id, ticket_price_usd,
CASE 
	WHEN ticket_price_usd < 200 THEN "Low"
    WHEN ticket_price_usd BETWEEN 200 AND 500 THEN "Medium"
    ELSE "High"
END AS ticket_category
FROM clean_payments;

# Q32. Find customers whose frequent flyer tier is either Gold or Platinum.
SELECT *
FROM clean_customers
WHERE frequent_flyer_tier IN ("Gold", "Platinum");