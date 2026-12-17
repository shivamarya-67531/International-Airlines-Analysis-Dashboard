USE international_airlines;

# Q33. Display customer IDs with their booking IDs.
SELECT customer_id, booking_id 
FROM clean_bookings;

# Q34. Display booking ID, customer ID and total payment.
SELECT b.booking_id, b.customer_id, p.total_amount_usd
FROM clean_bookings AS b
LEFT JOIN clean_payments AS p
ON b.booking_id = p.booking_id;

# Q35. Display customer information along with airline names.
SELECT c.customer_id, c.age, c.gender, c.nationality, c.frequent_flyer_tier, a.airline_name
FROM clean_customers AS c
LEFT JOIN clean_bookings AS b
ON c.customer_id = b.customer_id
LEFT JOIN clean_flights AS f
ON f.flight_number = b.flight_number
LEFT JOIN clean_airlines AS a
ON a.airline_code = f.airline_code;

# Q36. Find all customers, including customers who have never booked a flight.
SELECT c.customer_id, b.booking_id, c.age, c.gender, c.nationality, c.frequent_flyer_tier
FROM clean_customers AS c
LEFT JOIN clean_bookings AS b
ON b.customer_id = c.customer_id;

# Q37. Find customers who have never made a booking.
SELECT c.customer_id
FROM clean_customers AS c
INNER JOIN clean_bookings AS b
ON c.customer_id = b.customer_id
WHERE b.booking_id  IS NUll;