SELECT c1.full_name as customer_1,
	c2.full_name as customer_2
FROM customer c1
INNER JOIN customer c2 ON c1.city = c2.city  AND c1.customer_id < c2.customer_id
WHERE c1.manager_id = c2.manager_id