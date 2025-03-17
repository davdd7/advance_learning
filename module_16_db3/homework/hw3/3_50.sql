SELECT o.battle as battle_name
FROM Outcomes o
JOIN Ships s ON s.name = o.ship
WHERE s.class = 'Kongo'