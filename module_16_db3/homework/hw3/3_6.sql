SELECT p.maker as maker, l.speed as speed
FROM Product p
JOIN Laptop l ON l.model = p.model
WHERE l.hd >= 10
