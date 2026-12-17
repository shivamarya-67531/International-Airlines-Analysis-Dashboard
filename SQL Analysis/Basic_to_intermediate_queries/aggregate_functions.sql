USE international_airlines;

# Q17. Count the total number of customers.
SELECT COUNT(*) AS total_customers
FROM clean_customers;

# Q18. Find the total number of bookings.
SELECT COUNT(*) AS total_bookings
FROM clean_bookings;

# Q19. Calculate total airline revenue.
SELECT ROUND(SUM(total_amount_usd), 2) AS total_revenue
FROM clean_payments;

# Q20. Find the average ticket price.
SELECT ROUND(AVG(ticket_price_usd), 2) AS avg_ticket_price
FROM clean_payments;

# Q21. Find the highest ticket price.
SELECT MAX(ticket_price_usd) AS max_ticket_price
FROM clean_payments;

# Q22. Find the lowest ticket price.
SELECT MIN(ticket_price_usd) AS min_ticket_price
FROM clean_payments;