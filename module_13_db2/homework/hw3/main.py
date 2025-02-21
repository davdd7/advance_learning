import datetime
import sqlite3


generate_table_birds_sql = """
CREATE TABLE IF NOT EXISTS `table_birds` (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp VARCHAR(100) NOT NULL,
    bird_name VARCHAR(100) NOT NULL,
    bird_count NUMERIC NOT NULL
);
"""

logging_birds_to_table = """
INSERT INTO 'table_birds' 
(bird_name, timestamp, bird_count) 
VALUES (?, ?, ?);
"""

find_seeing_birds = """
SELECT EXISTS (
    SELECT 1
    FROM 'table_birds'
    WHERE bird_name = ?);
"""


def log_bird(
        cursor: sqlite3.Cursor,
        bird_name: str,
        date_time: str,
        count: int
) -> None:

    cursor.execute(logging_birds_to_table,
                   (
                       bird_name,
                       date_time,
                       count
                   ))


def check_if_such_bird_already_seen(
        cursor: sqlite3.Cursor,
        bird_name: str
) -> bool:

    executed = cursor.execute(find_seeing_birds, (bird_name, ))

    if executed.fetchone():
        return True
    else:
        return False


if __name__ == "__main__":
    print("Программа помощи ЮНатам v0.1")
    name: str = input("Пожалуйста введите имя птицы\n> ")
    count_str: str = input("Сколько птиц вы увидели?\n> ") # Эту строку я решил добавить в log_ird,
    # т.к. она не используется, но есть изначально

    count: int = int(count_str)
    right_now: str = datetime.datetime.now().isoformat()

    with sqlite3.connect("../homework.db") as connection:
        cursor: sqlite3.Cursor = connection.cursor()
        cursor.executescript(generate_table_birds_sql)

        if check_if_such_bird_already_seen(cursor, name): # Поменял местами с логированием (log_bird).
            # А то добавляю, а потом проверяю.
            # Фигня какая-то))

            print("Такую птицу мы уже наблюдали!")

        log_bird(cursor, name, right_now, count)



        connection.commit()
