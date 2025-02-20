import sqlite3
import csv


sql_testing_request = """
SELECT COUNT(*)
    FROM 'table_fees'
"""

sql_deleting_wrong_fees = """
DELETE
    FROM 'table_fees'
    WHERE truck_number = ? AND timestamp = ?;
"""


def sql_count(cursor: sqlite3.Cursor) -> int:
    ex = cursor.execute(sql_testing_request)
    res, *_ = ex.fetchone()
    return res


def delete_wrong_fees(
        cursor: sqlite3.Cursor,
        wrong_fees_file: str
) -> None:
    with open(wrong_fees_file, 'r') as fi:
        reader = csv.reader(fi)
        next(reader)

        cursor.executemany(sql_deleting_wrong_fees, reader)


if __name__ == "__main__":
    with sqlite3.connect("../homework.db") as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        before_executing = sql_count(cursor)
        delete_wrong_fees(cursor, "../wrong_fees.csv")
        conn.commit()
        after_executing = sql_count(cursor)
        print('Before executing was: {}. Deleted - {}. After executing DB len - {}'.format(
            before_executing,
            before_executing - after_executing,
            after_executing
        ))