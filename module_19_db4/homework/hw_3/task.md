### Перед выполнением задания запустите файл generate_practice_and_homework_db.py!

Используя вложенные запросы найдите всех учеников того преподавателя, кто задает самые простые задания (те задания, где средний бал самый высокий)

* задание со звездочкой: напишите этот же запрос с использованием одного из join

Решение без звёздочки:

```sql
SELECT 
    s.full_name
FROM 
    students s 
WHERE 
    s.group_id IN (
	SELECT 
	    sg.group_id
	FROM 
	    students_groups sg 
	WHERE 
	    sg.teacher_id = (
		SELECT 
		    a.teacher_id
		FROM 
		    assignments a 
		WHERE 
		    a.assisgnment_id = (
			SELECT 
			    ag.assisgnment_id 
			FROM 
			    assignments_grades ag 
			GROUP BY 
			    ag.assisgnment_id
			ORDER BY avg(grade) DESC
			LIMIT 1
			)
		)
	)
```

Решение с JOIN

```sql
SELECT s.full_name
FROM students s 
JOIN students_groups sg ON sg.group_id = s.group_id
JOIN (
	SELECT a.teacher_id
	FROM assignments a
	JOIN (
		SELECT ag.assisgnment_id 
		FROM assignments_grades ag
		GROUP BY ag.assisgnment_id
		ORDER BY avg(grade) DESC
		LIMIT 1
		) easiest_assignment ON easiest_assignment.assisgnment_id = a.assisgnment_id 
	) teacher_easiest_assignment ON teacher_easiest_assignment.teacher_id = sg.teacher_id
```

