import sqlite3


with sqlite3.connect('hw_3_database.db') as hw_db:
    cursor = hw_db.cursor()
    cursor.execute('SELECT COUNT(*) FROM "table_1"')
    result_1 = cursor.fetchone()
    cursor.execute('SELECT COUNT(*) FROM "table_2"')
    result_2 = cursor.fetchone()
    cursor.execute('SELECT COUNT(*) FROM "table_3"')
    result_3 = cursor.fetchone()

    cursor.execute('SELECT COUNT(DISTINCT value) FROM "table_1"')
    result_4 = cursor.fetchone()

    cursor.execute('SELECT COUNT(*) FROM "table_1" '
                   'JOIN "table_2" ON table_1.value = table_2.value')
    result_5 = cursor.fetchone()
    cursor.execute('SELECT COUNT(*) FROM('
                   'SELECT value FROM "table_1" '
                   'INTERSECT SELECT value FROM "table_2")')
    result_6 = cursor.fetchone()

    cursor.execute('SELECT COUNT(*) FROM "table_1" '
                   'JOIN "table_2" ON table_1.value = table_2.value '
                   'JOIN "table_3" ON table_1.value = table_3.value')
    result_7 = cursor.fetchone()


print(f'TASK 1:\ntable_1: {result_1[0]}\ntable_2: {result_2[0]}\ntable_3: {result_3[0]}\n')

print(f'TASK 2:\n unque in table_1: {result_4[0]}\n')

print(f'TASK 3:\nWITH INNER/JOIN: {result_5[0]}\nWITH INTERSECT: {result_6[0]}\n')

print(f'TASK 4:\ncount t_1 in t_2 and t_3: {result_7[0]}')
