## Решение задачи 2. Исследование продаж телефонов
#### Так как количество цветов небольшое, достаточно было вывести значения в отсортированном списке от бОльшего к меньшему. Это я сделал следующим выражением:
```SQLite
SELECT colour, COUNT(*) AS 'colour_purchase'
FROM table_phones, table_checkout 
WHERE table_phones.id = table_checkout.phone_id 
GROUP BY colour
ORDER BY colour_purchase DESC 
```
#### Но я решил, что если бы было 1000 цветов, то было бы не так просто. Поэтому решил иначе поступить:
1. Для поиска самого популярного цвета добавил LIMIT:
```SQLite
SELECT colour, COUNT(*) AS 'colour_purchase'
FROM table_phones, table_checkout 
WHERE table_phones.id = table_checkout.phone_id 
GROUP BY colour
ORDER BY colour_purchase DESC 
LIMIT 1
```
2. Чтобы найти синий и красный добавил их в фильтр поиска
```SQLite
SELECT colour, COUNT(*) AS 'colour_purchase'
FROM table_phones, table_checkout 
WHERE table_phones.id = table_checkout.phone_id AND table_phones.colour in ('красный', 'синий')
GROUP BY colour
ORDER BY colour_purchase DESC 
```
3. Ну и зафиналил поиском непопулярного цвета:
```SQLite
SELECT colour, COUNT(*) AS 'colour_purchase'
FROM table_phones, table_checkout 
WHERE table_phones.id = table_checkout.phone_id
GROUP BY colour
ORDER BY colour_purchase ASC 
LIMIT 1
```