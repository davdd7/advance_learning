import time

import requests
from multiprocessing.pool import ThreadPool
from datetime import datetime


URL = 'http://127.0.0.1:8080/timestamp/{}'
FILENAME = 'request.log'

def worker(fi):
    start = time.time()
    while time.time() - start < 20:
        timestamp_request = datetime.timestamp(datetime.now())
        response = requests.get(URL.format(timestamp_request))
        fi.write(response.content.decode(encoding='UTF-8') + '\n')
        time.sleep(1)

new_response = requests.get(URL.format(datetime.timestamp(datetime.now())))
date = new_response.content.decode().split()
print(date[0])



