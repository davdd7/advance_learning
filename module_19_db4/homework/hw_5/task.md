### Перед выполнением задания запустите файл generate_practice_and_homework_db.py!

Узнайте все про группы! Количество учеников, средняя оценка, сколько человек не сдали работы и сколько опоздали со задачей работы. И сколько в каждой группе было повторных попыток сдать работу.

```sql
SELECT 
	s.group_id,
	table_count.stud_count,
	table_avg_grade.avg_grade,
	table_no_grade.no_grade,
	table_overdue.overdue_cnt,
	table_group_retries.group_retries
FROM students s
LEFT JOIN (
	SELECT
		group_id,
		COUNT(*) AS stud_count
	FROM students s 
	GROUP BY group_id
) table_count ON table_count.group_id = s.group_id
LEFT JOIN (
	SELECT 
		s.group_id,
		avg(ag.grade) AS avg_grade
	FROM students s 
	JOIN assignments_grades ag ON ag.student_id = s.student_id
	GROUP BY group_id 		
) table_avg_grade ON table_avg_grade.group_id = s.group_id
LEFT JOIN (
	SELECT 
		s.group_id,
		COUNT(*) AS no_grade
	FROM students s 
	JOIN assignments_grades ag ON ag.student_id = s.student_id
	WHERE ag.grade < 3
	GROUP BY s.group_id
) table_no_grade ON table_no_grade.group_id = s.group_id 
LEFT JOIN (
	SELECT
		s.group_id,
		COUNT(*) AS overdue_cnt
	FROM students s
	JOIN assignments a ON a.group_id = s.group_id
	JOIN assignments_grades ag ON ag.student_id = s.student_id
	WHERE ag.date > a.due_date
	GROUP BY s.group_id
) table_overdue ON table_overdue.group_id = s.group_id 
LEFT JOIN (
	SELECT
	s.group_id,
	sum(retries) AS group_retries 
FROM students s
JOIN (
	SELECT
		ag.student_id,
		ag.assisgnment_id,
		COUNT(*) - 1 AS retries
	FROM assignments_grades ag 
	GROUP BY ag.student_id, ag.assisgnment_id 
	HAVING COUNT(*) > 1
) table_stud_retries ON s.student_id = table_stud_retries.student_id
GROUP BY s.group_id
) table_group_retries ON s.group_id = table_group_retries.group_id 
GROUP BY s.group_id
```
