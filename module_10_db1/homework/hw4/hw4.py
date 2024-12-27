import sqlite3


with sqlite3.connect('hw_4_database.db') as conn:
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) FROM salaries WHERE salary < 5000')
    result_1 = cursor.fetchone()[0]

    cursor.execute('SELECT AVG(salary) FROM salaries')
    result_2 = cursor.fetchone()[0]

    cursor.execute('SELECT salary FROM salaries '
                   'ORDER BY salary '
                   'LIMIT (2 - (SELECT COUNT(*) FROM salaries) % 2) '
                   'OFFSET (SELECT (COUNT(*) - 1) / 2 FROM salaries)')
    result_3 = cursor.fetchone()[0]

    # request = ('WITH TOP10 AS (SELECT SUM(salary) FROM '
    #            '(SELECT SUM(salary) FROM salaries ORDER BY salary LIMIT (TOTAL_CNT * 0.1))), '
    #            'TOTAL_CNT AS (SELECT COUNT(*) FROM salaries), '
    #            'TOTAL_SAL AS (SELECT SUM(salary) FROM (SELECT SUM(salary) FROM salaries)), '
    #            'ANOTHER AS (TOTAL_SAL - TOP10)'
    #            'SELECT 100 * ROUND(TOP10 / ANOTHER, 2)')

    request = ('WITH TOTAL_COUNT(Value) AS (SELECT COUNT(*) FROM salaries), '
               'TOTAL_SALARIES(Value) AS (SELECT SUM(salary) FROM salaries), '
               'TOP10(Value) AS (SELECT salary FROM salaries ORDER BY salary DESC LIMIT ((SELECT Value FROM TOTAL_COUNT) * 0.1)), '
               'TOP10SUM(Value) AS (SELECT SUM(Value) FROM TOP10), '
               'ANOTHER(Value) AS (SELECT (SELECT Value FROM TOTAL_SALARIES) - (SELECT Value FROM TOP10SUM)) '
               'SELECT ROUND(100 * (SELECT Value FROM TOP10SUM) / (SELECT Value FROM ANOTHER), 2)')

    # request = ('WITH TotalCount AS (SELECT COUNT(*) AS total_cnt FROM salaries), '
    #            'Top10Percent AS (SELECT SUM(salary) AS top_10 '
    #            'FROM salaries ORDER BY salary LIMIT (total_cnt FROM TotalCount) * 0.1, '
    #            'TotalSum AS (SELECT SUM(salary) AS total_sum FROM salaries), '
    #            'Another90 AS (SELECT total sum - (SELECT top_10 FROM Top10Percent) AS another FROM TotalSum) '
    #            'SELECT 100 * ROUND((SELECT top_10 FROM Top10Percent) / (SELECT another FROM Another90), 2)')

    cursor.execute(request)
    result_4 = cursor.fetchone()[0]

print(result_1)
print(round(result_2, 2))
print(result_3)
print(result_4)
