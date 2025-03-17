SELECT c.class as general_ship_name
FROM Classes c
JOIN Ships s ON s.name = c.class

UNION

SELECT c.class as general_ship_name
FROM Classes c
JOIN Outcomes o ON o.ship = c.class