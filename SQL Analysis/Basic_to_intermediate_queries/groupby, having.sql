USE international_airlines;

# Q23. Count customers by nationality.
SELECT nationality, COUNT(customer_id) AS total_customers
FROM clean_customers
GROUP BY nationality;

# Q24. Find total bookings for each booking status.
SELECT booking_status, COUNT(booking_id) AS total_bookings
FROM clean_bookings
GROUP BY booking_status;

# Q25. Calculate total revenue by payment method.
SELECT payment_method, ROUND(SUM(total_amount_usd), 2) AS total_revenue
FROM clean_payments
GROUP BY payment_method;

# Q26. Calculate average ticket price for each travel class.
SELECT clean_bookings.travel_class AS travel_class, ROUND(Avg(clean_payments.ticket_price_usd), 2) AS avg_ticket_price
FROM clean_payments
INNER JOIN clean_bookings
ON clean_bookings.booking_id = clean_payments.booking_id
GROUP BY clean_bookings.travel_class;

# Q27. Find airlines having more than 1 booking.
SELECT flight_number, COUNT(booking_id) AS total_bookings
FROM clean_bookings
GROUP BY flight_number
HAVING total_bookings > 1
ORDER BY total_bookings DESC;