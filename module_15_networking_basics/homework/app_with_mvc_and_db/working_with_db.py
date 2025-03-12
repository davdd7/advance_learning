import sqlite3
from datetime import datetime


DB = 'rest_api_db.db'

sql_creating_tables = """
CREATE TABLE IF NOT EXISTS 'table_rooms' (
    room_id INTEGER PRIMARY KEY AUTOINCREMENT,
    floor INTEGER NOT NULL,
    beds INTEGER NOT NULL,
    guest_num INTEGER NOT NULL,
    price INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS 'table_bookings' (
    booking_id INTEGER PRIMARY KEY AUTOINCREMENT,
    room_id INTEGER NOT NULL,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    check_in TEXT NOT NULL,
    check_out TEXT NOT NULL
);
"""

sql_add_room = """
INSERT INTO 'table_rooms' 
(floor, beds, guest_num, price)
VALUES (?, ?, ?, ?)
"""

sql_select_rooms_with_guest = """
SELECT * 
    FROM 'table_rooms'
    WHERE guest_num >= ?
"""

sql_select_booking_dates_for_check = """
SELECT check_in, check_out
    FROM 'table_bookings'
    WHERE room_id = ?
"""

sql_add_booking = """
INSERT INTO 'table_bookings'
(room_id, first_name, last_name, check_in, check_out)
VALUES (?, ?, ?, ?, ?)
"""


def create_tables() -> None:
    """
    Создает таблицы. Запускается перед запуском приложения
    @return:
    None
    """
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()
        cursor.executescript(sql_creating_tables)
        conn.commit()


def create_room(floor: int, beds: int, guest_num: int, price: int) -> None:
    """

    @param floor: кол-во комнат
    @param beds: кол-во кроватей
    @param guest_num: кол-во гостей
    @param price: стоимость
    @return:
    None
    """
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()
        cursor.execute(sql_add_room, (floor, beds, guest_num, price))
        conn.commit()


def find_rooms_with_guest_num(num: int) -> list[dict]:
    """
    Возвращает список комнат
    @param num: количество гостей
    @return:
    список комнат
    """
    filtered_rooms = []
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()
        rooms = cursor.execute(sql_select_rooms_with_guest, (num, )).fetchall()

        if not rooms:
            return filtered_rooms

        for room_id, floor, beds, guest_num, price in rooms:
            new_room = {
                'roomId': room_id,
                'floor': floor,
                'beds': beds,
                'guestNum': guest_num,
                'price': price
            }
            filtered_rooms.append(new_room)

        return filtered_rooms


def check_booking_room(check_in_date: str,
                       check_out_date: str, checking_room_id) -> bool:
    """
    Возвращает True, если комната свободна и False, если занята
    @param check_in_date:
    @param check_out_date:
    @param checking_room_id:
    @return:
    """
    check_in = datetime.strptime(check_in_date, '%Y%m%d')
    check_out = datetime.strptime(check_out_date, '%Y%m%d')
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()
        rows = cursor.execute(sql_select_booking_dates_for_check, (checking_room_id, )).fetchall()
        if not rows:
            return True

        for check_in_db, check_out_db in rows:
            check_in_date_format = datetime.strptime(check_in_db, '%Y%m%d')
            check_out_date_format = datetime.strptime(check_out_db, '%Y%m%d')

            if ((check_in_date_format <= check_in <= check_out_date_format) or
                    (check_in_date_format <= check_out <= check_out_date_format)):
                return False


    return True


def create_booking(room_id: int, first_name: str, last_name: str,
                   check_in: str, check_out: str) -> None:
    """
    Создание резерва комнаты
    @param room_id:
    @param first_name:
    @param last_name:
    @param check_in:
    @param check_out:
    @return:
    None
    """
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()
        cursor.execute(sql_add_booking, (room_id, first_name,
                                         last_name, check_in, check_out))
        conn.commit()