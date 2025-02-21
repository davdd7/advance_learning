import sqlite3
from datetime import datetime, timedelta


leisure_schedule = {
    0: 'футбол', 1: 'хоккей', 2: 'шахматы',
    3: 'SUP сёрфинг', 4: 'бокс',
    5: 'Dota2', 6: 'шах-бокс'
}

sql_request = """
SELECT id
    FROM 'table_friendship_employees'
    WHERE preferable_sport != ?
    LIMIT 10;
"""

sql_inserting = """
INSERT INTO 'table_friendship_schedule' (employee_id, date)
    VALUES (?, ?);
"""


def update_work_schedule(cursor: sqlite3.Cursor) -> None:

    start_date = datetime(2020, 1, 1)

    for i in range(366):
        current_day = start_date + timedelta(days=i)

        which_week_day = datetime.weekday(current_day)

        leisure_at_day = leisure_schedule[which_week_day]

        employees_id = cursor.execute(sql_request, (leisure_at_day, )).fetchall()
        data_for_inserting = [(emp_id[0], current_day.strftime('%Y-%m-%d'))
                              for emp_id in employees_id]

        cursor.executemany(sql_inserting, data_for_inserting)





    ...


if __name__ == '__main__':
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.executescript("""
        DELETE FROM 'table_friendship_schedule'
        """)
        update_work_schedule(cursor)
        conn.commit()
