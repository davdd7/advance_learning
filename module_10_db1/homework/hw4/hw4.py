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

    request = ('WITH TOTAL_COUNT(Value) AS (SELECT COUNT(*) FROM salaries), '
               'TOTAL_SALARIES(Value) AS (SELECT SUM(salary) FROM salaries), '
               'TOP10(Value) AS (SELECT salary FROM salaries ORDER BY salary DESC LIMIT ((SELECT Value FROM TOTAL_COUNT) * 0.1)), '
               'TOP10SUM(Value) AS (SELECT SUM(Value) FROM TOP10), '
               'ANOTHER(Value) AS (SELECT (SELECT Value FROM TOTAL_SALARIES) - (SELECT Value FROM TOP10SUM)) '
               'SELECT ROUND(100 * (SELECT Value FROM TOP10SUM) / (SELECT Value FROM ANOTHER), 2)')

    cursor.execute(request)
    result_4 = cursor.fetchone()[0]

print(f'Количество жителей с доходом ниже 5000: {result_1}\n')
print(f'Средний доход жителей: {round(result_2, 2)}\n')
print(f'Медианный доход жителей: {result_3}\n')
print(f'Социальное неравенство: {result_4}%')
