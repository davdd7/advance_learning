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

    # request = ('SELECT 100 * ROUND(X / 1, 2) WHERE'
    #            'X = SELECT SUM(salary) FROM TOP10, '
    #            'TOP10 = SELECT SUM(salary) FROM salaries ORDER BY salary LIMIT (TOTAL * 0.1), '
    #            'TOTAL = SELECT COUNT(*) FROM salaries')

    cursor.execute(request)
    result_4 = cursor.fetchone()[0]

print(result_1)
print(round(result_2, 2))
print(result_3)
print(result_4)
