import sqlite3
from sqlite3 import Cursor
from dataclasses import dataclass
from typing import Optional, Union


DATABASE_NAME = 'table_books.db'
BOOKS_TABLE_NAME = 'books'
AUTHOR_TABLE_NAME = 'authors'


@dataclass
class Author:
    first_name: str
    last_name: str
    middle_name: Optional[str] = None
    id: Optional[int] = None

    def __getitem__(self, item) -> Union[int, str]:
        return getattr(self, item)


@dataclass
class Book:
    title: str
    author: Author
    id: Optional[int] = None

    def __getitem__(self, item: str) -> Union[int, str]:
        return getattr(self, item)


def valid_name(name:str) -> bool:
    if not name:
        return False

    if not name[0].isupper():
        return False

    for char in name[1:]:
        if not (char.isalpha() and char.islower()) and char not in '\'" ':
            return False

    return True


def enable_foreign_key(cursor: Cursor) -> None:

    cursor.executescript(
        "PRAGMA foreign_keys = ON;"
    )


def create_db() -> None:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        enable_foreign_key(cursor)
        cursor.executescript(
            f"""
            
            CREATE TABLE IF NOT EXISTS `{BOOKS_TABLE_NAME}`(
                id INTEGER PRIMARY KEY AUTOINCREMENT, 
                title TEXT,
                author INTEGER NOT NULL REFERENCES authors(id) ON DELETE CASCADE
            );
            CREATE TABLE IF NOT EXISTS '{AUTHOR_TABLE_NAME}'(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                first_name VARCHAR(50) NOT NULL,
                last_name VARCHAR(50) NOT NULL,
                middle_name VARCHAR(50)
            );
            """
        )


def _get_author_obj_from_row(row:tuple) -> Author:
    return Author(id=row[0], first_name=row[1], last_name=row[2], middle_name=row[3])


def get_author_by_id(author_id: int) -> Optional[Author]:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"""
            SELECT * FROM {AUTHOR_TABLE_NAME}
            WHERE id = ?
            """,
            (author_id, )
        )
        author = cursor.fetchone()
        if author:
            return _get_author_obj_from_row(author)


def get_author_id_by_name(author:Author) -> Optional[Author]:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"""
            SELECT * FROM {AUTHOR_TABLE_NAME}
            WHERE first_name = ? 
            AND last_name = ? 
            AND middle_name = ? OR (? IS NULL AND middle_name IS NULL);
            """,
            (author.first_name, author.last_name, author.middle_name, author.middle_name)
        )
        author = cursor.fetchone()
        if author:
            return _get_author_obj_from_row(author)

def add_author(author: Author) -> Author:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"""
            INSERT INTO '{AUTHOR_TABLE_NAME}'
            (first_name, last_name, middle_name) VALUES (?, ?, ?)
            """,
            (author.first_name, author.last_name, author.middle_name)
        )
        author.id = cursor.lastrowid
        return author


def delete_author_by_id(author_id: int) -> None:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        enable_foreign_key(cursor)
        cursor.execute(
            f"""
            DELETE FROM {AUTHOR_TABLE_NAME}
            WHERE id = ?
            """,
            (author_id, )
        )
        conn.commit()


def _get_book_obj_from_row(row: tuple) -> Book:
    author_id_from_book = row[2]
    author_obj = get_author_by_id(author_id_from_book)
    if author_obj:
        return Book(id=row[0], title=row[1], author=author_obj)


def get_all_books() -> list[Book]:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(f'SELECT * FROM `{BOOKS_TABLE_NAME}`')
        all_books = cursor.fetchall()
        return [_get_book_obj_from_row(row) for row in all_books]


def add_book(book: Book) -> Book:
    if not book.author.id:
        author = get_author_id_by_name(book.author)
        if not author:
            book.author = add_author(book.author)
        else:
            book.author = author

    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"""
            INSERT INTO `{BOOKS_TABLE_NAME}` 
            (title, author) VALUES (?, ?)
            """,
            (book.title, book.author.id)
        )
        book.id = cursor.lastrowid
        return book


def get_book_by_id(book_id: int) -> Optional[Book]:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"""
            SELECT * FROM `{BOOKS_TABLE_NAME}` WHERE id = ?
            """,
            (book_id,)
        )
        book = cursor.fetchone()
        if book:
            return _get_book_obj_from_row(book)


def update_book_by_id(book: Book) -> None:
    if not book.author.id:
        author = get_author_id_by_name(book.author)
        if not author:
            book.author = add_author(book.author)
        else:
            book.author = author

    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"""
            UPDATE {BOOKS_TABLE_NAME}
            SET title = ?, author = ?
            WHERE id = ?
            """,
            (book.title, book.author.id, book.id)
        )
        conn.commit()


def delete_book_by_id(book_id: int) -> None:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        enable_foreign_key(cursor)
        cursor.execute(
            f"""
            DELETE FROM {BOOKS_TABLE_NAME}
            WHERE id = ?
            """,
            (book_id,)
        )
        conn.commit()


def get_book_by_title(book_title: str) -> Optional[Book]:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"""
            SELECT * FROM `{BOOKS_TABLE_NAME}` WHERE title = ?
            """,
            (book_title,)
        )
        book = cursor.fetchone()
        if book:
            return _get_book_obj_from_row(book)
