SELECT o.order_no as order_no,
	o.purchase_amount as purchase,
	o.date as date,
	c.full_name as customer_name,
	m.full_name as manager_name
FROM "order" o
JOIN customer c ON o.customer_id = c.customer_id
JOIN manager m ON o.manager_id = m.manager_id;