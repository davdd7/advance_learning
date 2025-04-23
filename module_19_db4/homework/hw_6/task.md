### Перед выполнением задания запустите файл generate_practice_and_homework_db.py!

Используя подзапросы выведите среднюю оценку тех заданий, где ученикам нужно было что-то прочитать и выучить

```sql
SELECT 
	a2.group_id, 
	avg(table_avg_lr_task.avg_task_read_listen) AS avg_rl_tasks
FROM assignments a2
JOIN (
	SELECT 
		a.assisgnment_id,
		avg(ag.grade) AS avg_task_read_listen
	FROM students s
	JOIN assignments a ON a.group_id  = s.group_id
	JOIN assignments_grades ag ON ag.student_id = s.student_id 
	GROUP BY a.assisgnment_id
	HAVING (
		a.assignment_text LIKE '%выучить%' OR a.assignment_text LIKE '%прочитать%'
	)
) table_avg_lr_task ON a2.assisgnment_id = table_avg_lr_task.assisgnment_id
GROUP BY a2.group_id
```
