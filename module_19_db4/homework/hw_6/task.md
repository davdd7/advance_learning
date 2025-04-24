### Перед выполнением задания запустите файл generate_practice_and_homework_db.py!

Используя подзапросы выведите среднюю оценку тех заданий, где ученикам нужно было что-то прочитать и выучить

```sql
SELECT 
	a2.group_id,
	avg(assig_table.total_grade)
FROM assignments a2
JOIN (
	SELECT
		a.assisgnment_id,
		ag.grade total_grade,
		a.assignment_text
	FROM assignments a
	JOIN assignments_grades ag ON ag.assisgnment_id = a.assisgnment_id
	WHERE (a.assignment_text LIKE '%выучить%' OR a.assignment_text LIKE '%прочитать%')
) assig_table ON assig_table.assisgnment_id = a2.assisgnment_id
GROUP BY a2.group_id
```
