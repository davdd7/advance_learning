import requests
import logging
from multiprocessing.pool import ThreadPool
from multiprocessing import Pool
import time
from datetime import datetime
import multiprocessing


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

URL = 'http://127.0.0.1:8080/timestamp/{}'

FILENAME = 'request1.log'

class MySuperClass(object):
    def __init__(self, fi, name):
        self.fi = fi
        self.name = name

    def writing(self):
        start = time.time()
        logger.info(f'started logger with name {self.name}')
        while time.time() - start < 20:
            timestamp_request = datetime.timestamp(datetime.now())
            response = requests.get(URL.format(timestamp_request))
            self.fi.write(response.content.decode(encoding='UTF-8') + '\n')
            time.sleep(1)


def worker(que: multiprocessing.Queue, some_file, name):
    obj = MySuperClass(some_file, name)
    que.put(obj, timeout=1)


if __name__ == '__main__':
    queue = multiprocessing.Queue()
    threads = []
    with open(FILENAME, 'a') as file:
        for i in range(10):
            pool = Pool(
                processes=1,
                initializer=worker,
                initargs=(queue, file, i)
            )

            pool.close()
            pool.join()

        while not queue.empty():
            some_obj = queue.get(timeout=0.1)
            some_obj.writing()


