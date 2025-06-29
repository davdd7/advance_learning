import requests
import time
import random
import threading

routes = ('one', 'two', 'three', 'four', 'error')

main_uri = 'http://app:5000/{}'

def run():
    while True:
        try:
            target = random.choice(routes)
            requests.get(main_uri.format(target))
        except:
            pass


if __name__ == '__main__':
    for _ in range(4):
        thread = threading.Thread(target=run)
        thread.daemon = True
        thread.start()

    while True:
        time.sleep(1)
