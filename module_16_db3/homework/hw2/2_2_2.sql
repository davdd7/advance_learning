SELECT full_name
FROM customer c
LEFT OUTER JOIN "order" o ON o.customer_id = c.customer_id
WHERE o.customer_id is NULL