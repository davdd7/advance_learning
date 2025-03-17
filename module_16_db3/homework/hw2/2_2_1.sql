SELECT customer_id, full_name
FROM customer c
WHERE customer_id NOT IN (SELECT customer_id FROM "order" o)