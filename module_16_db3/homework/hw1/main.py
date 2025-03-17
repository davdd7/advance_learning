import sqlite3


ENABLE_FOREIGN_KEY = "PRAGMA foreign_keys = ON;"

CREATE_ACTORS_TABLE = """
DROP TABLE IF EXISTS 'actors';

CREATE TABLE 'actors' (
    act_id INTEGER PRIMARY KEY AUTOINCREMENT,
    act_first_name VARCHAR(50) NOT NULL,
    act_last_name VARCHAR(50) NOT NULL,
    act_gender VARCHAR(1) NOT NULL
);
"""

CREATE_MOVIES_TABLE = """
DROP TABLE IF EXISTS 'movie';

CREATE TABLE 'movie' (
    mov_id INTEGER PRIMARY KEY AUTOINCREMENT,
    mov_title VARCHAR(50)
);
"""

CREATE_DIRECTORS_TABLE = """
DROP TABLE IF EXISTS 'director';

CREATE TABLE 'director' (
    dir_id INTEGER PRIMARY KEY AUTOINCREMENT,
    dir_first_name VARCHAR(50) NOT NULL,
    dir_last_name VARCHAR(50) NOT NULL
);
"""

CREATE_ROLE_TABLE = """
DROP TABLE IF EXISTS 'movie_cast';

CREATE TABLE 'movie_cast' (
    role VARCHAR(50) NOT NULL,
    act_id INTEGER NOT NULL,
    mov_id INTEGER NOT NULL,
    FOREIGN KEY(act_id) REFERENCES actors(act_id) ON DELETE CASCADE,
    FOREIGN KEY(mov_id) REFERENCES movie(mov_id) ON DELETE CASCADE
);
"""

CREATE_OSCAR_TABLE = """
DROP TABLE IF EXISTS 'oscar_awarded';

CREATE TABLE 'oscar_awarded' (
    award_id INTEGER PRIMARY KEY AUTOINCREMENT,
    mov_id INTEGER NOT NULL REFERENCES movie(mov_id) ON DELETE CASCADE
);
"""

CREATE_MOVIE_DIRECTION_TABLE = """
DROP TABLE IF EXISTS 'movie_direction';

CREATE TABLE 'movie_direction' (
    dir_id INTEGER NOT NULL REFERENCES director(dir_id) ON DELETE CASCADE,
    mov_id INTEGER NOT NULL REFERENCES movie(mov_id) ON DELETE CASCADE
);
"""

def create_tables_with_py():
    with sqlite3.connect('db_with_py_scripts.db') as conn:
        cursor = conn.cursor()
        cursor.executescript(ENABLE_FOREIGN_KEY)
        cursor.executescript(CREATE_ACTORS_TABLE)
        cursor.executescript(CREATE_MOVIES_TABLE)
        cursor.executescript(CREATE_DIRECTORS_TABLE)
        cursor.executescript(CREATE_ROLE_TABLE)
        cursor.executescript(CREATE_OSCAR_TABLE)
        cursor.executescript(CREATE_MOVIE_DIRECTION_TABLE)


def create_table_with_sql_file():
    with open('hw_1_script.sql', 'r') as sql_file:
        sql_script = sql_file.read()

    with sqlite3.connect('db_with_sql_file.db') as conn2:
        cursor2 = conn2.cursor()
        cursor2.executescript(sql_script)


if __name__ == '__main__':
    create_tables_with_py()
    create_table_with_sql_file()