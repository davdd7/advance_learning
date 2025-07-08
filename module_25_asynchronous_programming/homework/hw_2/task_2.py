import multiprocessing
import time
import requests
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

URL = "https://cataas.com/cat"
FILE_PATH = Path(__file__).parent / 'cats'
FILE_PATH.mkdir(exist_ok=True, parents=True)
FILE_PATH = FILE_PATH.absolute()

def get_thread_process_cat(idx:int=1):
    result = requests.get(URL)

    write_path = "{}/{}.png".format(FILE_PATH, idx)
    with open(write_path, 'wb') as fi:
        fi.write(result.content)


def threadpoolexecutor_func():
    start = time.time()
    with ThreadPoolExecutor(max_workers=100) as executor:
        executor.map(get_thread_process_cat, [i for i in range(100)])

    print('Время выполнения на тредах: {:.4}'.format(time.time() - start))

def multiprocess_func():
    pool = multiprocessing.Pool(processes=multiprocessing.cpu_count())
    start = time.time()
    pool.map(get_thread_process_cat, [i for i in range(100)])
    pool.close()
    pool.join()
    print('Время выполнения на процессах: {:.4}'.format(time.time() - start))


if __name__ == '__main__':
    threadpoolexecutor_func()
    multiprocess_func()