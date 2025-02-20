import sqlite3

sql_truck_request = """
SELECT *
    FROM 'table_truck_with_vaccine'
    WHERE truck_number = ? AND temperature_in_celsius NOT BETWEEN 16 and 20;
"""


def check_if_vaccine_has_spoiled(
        cursor: sqlite3.Cursor,
        truck_number: str
) -> bool:
    executed = cursor.execute(sql_truck_request, (truck_number, ))
    if len(executed.fetchall()) >= 3:
        return True
    else:
        return False


if __name__ == '__main__':
    truck_number: str = input('Введите номер грузовика: ')
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        spoiled: bool = check_if_vaccine_has_spoiled(cursor, truck_number)
        print('Испортилась' if spoiled else 'Не испортилась')
        conn.commit()
