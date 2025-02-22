import sqlite3
from typing import Any, Optional, List

DATA: List[dict] = [
    {'id': 0, 'title': 'A Byte of Python', 'author': 'Swaroop C. H.'},
    {'id': 1, 'title': 'Moby-Dick; or, The Whale', 'author': 'Herman Melville'},
    {'id': 3, 'title': 'War and Peace', 'author': 'Leo Tolstoy'},
]


class Book:

    def __init__(self, id: int, title: str, author: str, count: int=0) -> None:
        self.id: int = id
        self.title: str = title
        self.author: str = author
        self.count: int = count

    def __getitem__(self, item: str) -> Any:
        return getattr(self, item)


def init_db(initial_records: List[dict]) -> None:
    with sqlite3.connect('table_books.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(
            """
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='table_books'; 
            """
        )
        exists: Optional[tuple[str,]] = cursor.fetchone()
        # now in `exist` we have tuple with table name if table really exists in DB
        if not exists:
            cursor.executescript(
                """
                CREATE TABLE `table_books` (
                    id INTEGER PRIMARY KEY AUTOINCREMENT, 
                    title TEXT, 
                    author TEXT
                );
                """
            )
            cursor.executemany(
                """
                INSERT INTO `table_books`
                (title, author) VALUES (?, ?)
                """,
                [
                    (item['title'], item['author'])
                    for item in initial_records
                ]
            )


def add_new_book_to_db(data: tuple) -> None:
    with sqlite3.connect('table_books.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO 'table_books' 
            (title, author) VALUES (?, ?);
            """,
            data
        )


def books_count() -> int:
    with sqlite3.connect('table_books.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(
            """
            SELECT COUNT(*)
                FROM 'table_books'
            """
        )
        return cursor.fetchone()[0]


def find_books_with_author(name: str) -> List[Book]:
    with sqlite3.connect('table_books.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(
            """
            SELECT *
                FROM 'table_books'
                WHERE author = ?
            """,
            (name, )
        )
        return [Book(*row) for row in cursor.fetchall()]


def add_new_column():
    with sqlite3.connect('table_books.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.executescript("""
        ALTER TABLE 'table_books' ADD COLUMN count INTEGER
        """)

def update_all_popularity():
    with sqlite3.connect('table_books.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.executescript("""
        UPDATE 'table_books'
            SET count = 0
        """)


def add_popularity_point(book_id: int) -> None:

    with sqlite3.connect('table_books.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE 'table_books'
                SET count = count + 1
                WHERE id = ?;
            """,
            (book_id, )
        )
        conn.commit()


def check_book_popularity(book_id: int) -> int:
    with sqlite3.connect('table_books.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(
            """
            SELECT count
                FROM 'table_books'
                WHERE id = ?
            """,
            (book_id, )
        )
        count, *_ = cursor.fetchone()
        print(count)
        return count


def get_book_with_id(book_id: int) -> List[Book]:


    with sqlite3.connect('table_books.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(
            """
            SELECT * FROM `table_books`
                WHERE id = ?
            """,
            (book_id, )
        )

        return [Book(*row) for row in cursor.fetchall()]


def get_all_books() -> List[Book]:
    with sqlite3.connect('table_books.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(
            """
            SELECT * from `table_books`
            """
        )
        return [Book(*row) for row in cursor.fetchall()]

if __name__ == '__main__':
    # add_popularity_point(2)
    # check_book_popularity(2)
    ...
    # get_book_with_id(2)
    # add_new_column()
    # update_all_popularity()
