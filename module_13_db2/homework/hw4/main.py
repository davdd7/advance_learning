import sqlite3


IVAN_SALARY = 0

take_ivan_salary = """
SELECT salary
    FROM 'table_effective_manager'
    WHERE id = 1;
"""

take_salary_from_db = """
SELECT *
    FROM 'table_effective_manager'
    WHERE name LIKE ? AND id > 1;
"""

delete_expensive_employee = """
DELETE
    FROM 'table_effective_manager'
    WHERE id = ?;
"""

give_panhandler_more_money = """
UPDATE 'table_effective_manager'
    SET salary = ?
    WHERE id = ?;
"""

def delete_employee(c: sqlite3.Cursor, emp_id: int) -> None:
    c.execute(delete_expensive_employee, (emp_id, ))
    print('Увольняем')


def raise_salary(c: sqlite3.Cursor, emp_id: int, new_salary: int) -> None:
    c.execute(give_panhandler_more_money, (new_salary, emp_id))
    print('Повышаем')

def ivan_sovin_the_most_effective(
        cursor: sqlite3.Cursor,
        name: str,
) -> None:
    query = cursor.execute(take_salary_from_db, (f'{name.title()}%', ))
    some_emp = query.fetchone() # Не стал обрабатывать, если их получилось очень много. Беру первого.

    emp_id = some_emp[0]
    emp_salary = some_emp[2]

    if emp_salary * 1.1 > IVAN_SALARY:
        delete_employee(cursor, emp_id)
    else:
        raise_salary(cursor, emp_id, round(emp_salary * 1.1))


if __name__ == '__main__':
    name: str = input('Введите имя сотрудника: ')
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        IVAN_SALARY, *_ = cursor.execute(take_ivan_salary).fetchone()

        ivan_sovin_the_most_effective(cursor, name)
        conn.commit()
