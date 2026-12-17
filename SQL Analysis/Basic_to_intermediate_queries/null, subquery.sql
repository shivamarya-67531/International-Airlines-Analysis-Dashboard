USE international_airlines;

# Q38. Find customers whose gender information is missing.
SELECT * 
FROM clean_customers
WHERE gender IS NULL;

# Q39. Find bookings having a ticket price greater than the average ticket price.
SELECT *
FROM clean_payments
WHERE ticket_price_usd > 
(
	SELECT AVG(ticket_price_usd)
	FROM clean_payments
);

# Q40. Find the second-highest ticket price.
SELECT ticket_price_usd
FROM clean_payments
WHERE ticket_price_usd <
(
	SELECT MAX(ticket_price_usd)
    FROM clean_payments
)
ORDER BY ticket_price_usd DESC
LIMIT 1;

SELECT * 
FROM clean_customers
WHERE customer_id IN 
(
SELECT customer_id
FROM clean_bookings 
WHERE booking_status = "Completed"
);