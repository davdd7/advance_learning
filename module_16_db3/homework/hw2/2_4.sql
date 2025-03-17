SELECT o.order_no as order_no,
	c.full_name as customer_name
FROM "order" o
INNER JOIN customer c ON o.customer_id = c.customer_id
WHERE o.manager_id is NULL