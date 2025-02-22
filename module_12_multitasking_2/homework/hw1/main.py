import sqlite3
import requests
import logging
import time
import multiprocessing
from multiprocessing.pool import ThreadPool


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

DB = 'swapi.db'
TABLE_NAME = 'my_swapi_table'
URL = 'https://swapi.dev/api/people/{}/'

def create_db() -> str:
    """
    Creating DB if not exists
    @return:
    str
    """

    logger.info('Creating table')

    columns = ''
    names = ''

    req = requests.get(URL.format('1'))
    for i in req.json().keys():
        columns += i + ' TEXT, '
        names += i + ', '

    conn = sqlite3.connect(DB)
    try:

        creating_cursor = conn.cursor()
        creating_cursor.execute('CREATE TABLE IF NOT EXISTS {} ({})'.format(
            TABLE_NAME,
            columns[:-2]
        ))

        logger.info('Table created')
    finally:
        conn.close()
    return names[:-2]



def db_writing(string_response: str, names: str) -> None:
    """
    Write to DB
    @param string_response:
    response SW people
    @return:
    None
    """
    req_st = time.time()
    response = requests.get(string_response)
    logger.info('Getting request time {:.4}'.format(
        time.time() - req_st
    ))
    values = ''
    logger.info('Start writing to DB')

    start = time.time()
    with sqlite3.connect(DB) as conn:
        write_cursor = conn.cursor()
        for key, val in response.json().items():
            if isinstance(val, str):
                values += '"' + str(val) + '", '
            else:
                some_list = '"('
                for j in val:
                    some_list += str(j) + ', '
                values += some_list + ')", '

        write_cursor.execute('INSERT INTO {} ({}) VALUES ({})'.format(
            TABLE_NAME,
            names,
            values[:-2]
        ))
        logger.info('Writing time - {:.4}'.format(
            time.time() - start
        ))


def response_with_process_pool(names: str) -> None:

    logger.info('Start check with Pool')
    pool = multiprocessing.Pool(processes=multiprocessing.cpu_count())
    start = time.time()
    pool.starmap(db_writing, [(URL.format(i + 1), names) for i in range(10)])
    pool.close()
    pool.join()
    logger.info('Pool method in {:.4}'.format(
        time.time() - start
    ))
    ...


def response_with_threading_pool(names) -> None:
    logger.info('Start check with ThreadPool')
    pool = ThreadPool(processes=multiprocessing.cpu_count() * 10)
    start = time.time()
    pool.starmap(db_writing, [(URL.format(i + 1), names) for i in range(10)])
    pool.close()
    pool.join()
    logger.info('ThreadPool method in {:.4}'.format(
        time.time() - start
    ))
    ...


def main():
    names = create_db()
    response_with_process_pool(names)
    response_with_threading_pool(names)

# if __name__ == '__main__':
#     main()