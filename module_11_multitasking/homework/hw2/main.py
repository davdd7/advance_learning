import requests
import sqlite3
import time
import logging
import threading

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

conn = sqlite3.connect('swapi.db')
cursor = conn.cursor()

URL = 'https://swapi.dev/api/people/{}/'

req = requests.get(URL.format('1'))
request_json = req.json().keys()
columns = ''
names = ''
for i in request_json:
    columns += i + ' TEXT, '
    names += i + ', '


print(columns[:-2])

cursor.execute('CREATE TABLE IF NOT EXISTS my_swapi_table ({})'.format(columns[:-2]))

cursor.close()

def db_writing(req_to_db: requests.Response):
    values = ''
    for key, val in req_to_db.json().items():
        if isinstance(val, str):
            values += '"' + str(val) + '", '
        else:
            some_list = '"('
            for j in val:
                some_list += str(j) + ', '
            values += some_list + ')", '

    new_conn = sqlite3.connect('swapi.db')
    new_cursor = new_conn.cursor()
    new_cursor.execute('INSERT INTO my_swapi_table ({}) VALUES ({})'.format(
        names[:-2],
        values[:-2]))

    new_conn.close()


def simple_threading():
    start = time.time()
    count = 0
    for i_simple in range(20):
        count += 1

        req_to_db = requests.get(URL.format(str(i_simple + 1)))
        if req_to_db.status_code == 200:
            db_writing(req_to_db)
        else:
            continue

    logger.info('simple_method. COUNT {}. time executing is {:.4} seconds'.format(count,
        (time.time() - start)
    ))


def multithreading_execution():
    start = time.time()
    count = 0
    threads = []
    for i_exec in range(20):
        count += 1
        req_to_db_mt = requests.get(URL.format(str(i_exec + 1)))
        if req_to_db_mt.status_code == 200:
            thread = threading.Thread(target=db_writing, args=(req_to_db_mt, ))
            thread.start()
            threads.append(thread)
        else:
            continue

    for i_thread in threads:
        i_thread.join()

    logger.info('multithreading method. COUNT {}. execution time {:.4} sec'.format(count,
                                                                                   (time.time() - start)))

def pulti_writing(req_to_db: requests.Response, some_cursor: sqlite3.Cursor):
    values = ''
    for key, val in req_to_db.json().items():
        if isinstance(val, str):
            values += '"' + str(val) + '", '
        else:
            some_list = '"('
            for j in val:
                some_list += str(j) + ', '
            values += some_list + ')", '
    some_cursor.execute('INSERT INTO my_swapi_table ({}) VALUES ({})'.format(names[:-2], values[:-2]))


def multi_pulti_threading():
    pulti_conn = sqlite3.connect('swapi.db', check_same_thread=False)
    pulti_cursor = pulti_conn.cursor()
    start = time.time()
    count = 0
    threads = []
    for i_exec in range(20):
        count += 1
        req_to_db_mt = requests.get(URL.format(str(i_exec + 1)))
        if req_to_db_mt.status_code == 200:
            thread = threading.Thread(target=pulti_writing, args=(req_to_db_mt, pulti_cursor))
            thread.start()
            threads.append(thread)
        else:
            continue

    for i_thread in threads:
        i_thread.join()

    logger.info('multi-pulti method. COUNT {}. execution time {:.4} sec'.format(count,
                                                                                   (time.time() - start)))




def main():
    simple_threading()
    multithreading_execution()
    multi_pulti_threading()


if __name__ == '__main__':
    main()

