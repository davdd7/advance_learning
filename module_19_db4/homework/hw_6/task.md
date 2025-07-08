### Перед выполнением задания запустите файл generate_practice_and_homework_db.py!

Используя подзапросы выведите среднюю оценку тех заданий, где ученикам нужно было что-то прочитать и выучить

```sql
SELECT
	a.assisgnment_id,
	avg(ag.grade) avg_grade,
	a.assignment_text
FROM assignments a
JOIN assignments_grades ag ON ag.assisgnment_id = a.assisgnment_id
GROUP BY a.assisgnment_id
HAVING (a.assignment_text LIKE '%выучить%' OR a.assignment_text LIKE '%прочитать%')
```
