import time
import requests
from datetime import datetime
import threading
from queue import Queue
import logging


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

URL = 'http://127.0.0.1:8080/timestamp/{}'
FILENAME = 'request2.log'

log_queue = Queue()

def log_writing():
    while True:
        log_entry = log_queue.get()
        if log_entry is None:
            break
        with open(FILENAME, 'a') as fi:
            fi.write(log_entry + '\n')
        log_queue.task_done()


def worker(worker_id):
    start = time.time()
    logger.info(f'Worker with id {worker_id} start work')
    while time.time() - start < 20:
        timestamp_req = datetime.timestamp(datetime.now())
        response = requests.get(URL.format(timestamp_req))
        date = response.content.decode().split()[0]
        log_queue.put(str(timestamp_req) + ' ' + date, timeout=0.05)
        time.sleep(1)

if __name__ == '__main__':
    writing_thread = threading.Thread(target=log_writing)
    writing_thread.start()


    threads = []
    for i in range(10):
        response_thread = threading.Thread(target=worker, args=(i + 1, ))
        response_thread.start()
        threads.append(response_thread)
        time.sleep(1)

    for t in threads:
        t.join()

    log_queue.put(None)
    writing_thread.join()


