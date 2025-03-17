SELECT DISTINCT p.maker as Maker
FROM Product p
JOIN PC pk ON pk.model = p.model
WHERE pk.speed >= 450