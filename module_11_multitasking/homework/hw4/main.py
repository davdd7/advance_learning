import logging
import threading
import random
import time
import queue


pq = queue.PriorityQueue()
LOCK = threading.Lock()

class Task:
    def __init__(self, name: str, priority: int):
        self.name = name
        self.priority = priority
        self.sleeptime = random.uniform(0, 1)

    def __lt__(self, other):
        return self.priority < other.priority

    def run(self):
        print(f'> running {self.name}(priority={self.priority}. working time({self.sleeptime}')
        time.sleep(self.sleeptime)


class Producer(threading.Thread):
    def __init__(self, priority_queue):
        super().__init__()
        self.priority_queue = priority_queue

    def run(self):
        print('Producer: running')
        with LOCK:
            for i_task in range(10):

                self.priority_queue.put(Task(f'TASK{i_task + 1}', rand_priority()))


class Consumer(threading.Thread):
    def __init__(self, priority_queue):
        super().__init__()
        self.priority_queue = priority_queue

    def run(self):
        print('Consumer: running')
        with LOCK:
            while not pq.empty():
                task = self.priority_queue.get()
                task.run()
            print('Consumer: Done')


def rand_priority():
    return random.randint(0, 4)

def main():
    prod = Producer(pq)
    cons = Consumer(pq)
    prod.start()
    cons.start()



if __name__ == '__main__':
    main()