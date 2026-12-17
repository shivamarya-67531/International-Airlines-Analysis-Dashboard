USE international_airlines;

# Q12. Display customers according to age in ascending order.
SELECT * FROM clean_customers ORDER BY age ASC;

# Q13. Display customers according to age in descending order.
SELECT * FROM clean_customers ORDER BY age DESC;

# Q14. Find the 10 oldest customers.

# Q15. Find the 10 cheapest airline bookings.
SELECT * FROM clean_payments
ORDER BY ticket_price_usd ASC
LIMIT 10;

# Q16. Find customers whose nationality starts with 'S'.
SELECT * FROM clean_customers
WHERE nationality LIKE "S%";