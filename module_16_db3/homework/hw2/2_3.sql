SELECT o.order_no as order_no,
	c.full_name as customer_name,
	m.full_name as manager_name
FROM "order" o
INNER JOIN customer c ON o.customer_id = c.customer_id
INNER JOIN manager m ON m.manager_id = o.manager_id
WHERE c.city != m.city