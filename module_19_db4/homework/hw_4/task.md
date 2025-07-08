### Перед выполнением задания запустите файл generate_practice_and_homework_db.py!

Используя вложенные запросы посчитайте среднее, макс и мин количество просроченных заданий для каждого класса.

* задание со звездочкой: напишите этот же запрос с использованием одного из join


Решение 2

```sql
SELECT 
	s.group_id,
	avg(overdue_counts.overdue_count) AS avg_overdue_count,
	max(overdue_counts.overdue_count) AS max_overdue_count,
	min(overdue_counts.overdue_count) AS min_overdue_count
FROM
	students s
JOIN (
	SELECT 
		s2.group_id,
		s2.student_id,
		COUNT(*) AS overdue_count
	FROM 
		students s2
	JOIN assignments a ON a.group_id = s2.group_id
	JOIN assignments_grades ag ON ag.student_id = s2.student_id
	WHERE
		ag.date > a.due_date
	GROUP BY 
	    s2.student_id
) overdue_counts ON overdue_counts.group_id = s.group_id
GROUP BY s.group_id
```