from multiprocessing.pool import ThreadPool
import logging
import time

from client import SomeClient, SomeClientSession

COUNT = (10, 100, 1000)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def with_threadpool():
    client = SomeClient()
    client_ws = SomeClientSession()
    with ThreadPool(processes=50) as pool:

        for cnt in COUNT:
            start = time.time()
            tasks = [pool.apply_async(client.get_all_books) for _ in range(cnt)]
            [task.get() for task in tasks]
            print('Session client with threadpool in {} times responses is {:.4} s.'.format(
                cnt,
                time.time() - start
            ))

        for cnt in COUNT:
            start = time.time()

            tasks = [pool.apply_async(client_ws.get_all_books) for _ in range(cnt)]
            [task.get() for task in tasks]
            print('NOTSession client with threadpool in {} times responses is {:.4} s.'.format(
                cnt,
                time.time() - start
            ))
    ...

def without_threadpool():
    client = SomeClient()
    client_ws = SomeClientSession()
    for cnt in COUNT:
        start = time.time()
        for _ in range(cnt):
            client.get_all_books()
        print('Session client in {} times responses is {:.4} s.'.format(
            cnt,
            time.time() - start
        ))
    for cnt in COUNT:
        start = time.time()
        for _ in range(cnt):
            client_ws.get_all_books()
        print('NOTSession client in {} times responses is {:.4} s.'.format(
            cnt,
            time.time() - start
        ))
    ...

if __name__ == '__main__':
    with_threadpool()
    without_threadpool()