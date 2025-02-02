import logging
import random
import threading
import time
from typing import List

TOTAL_TICKETS: int = 10 # Билеты, которые уже зарезервировали места
PLACES: int = 30 # Места, на которые моно подготовить билеты
CASH_REGISTERS: int = 4 # Количество открытых касс

logging.basicConfig(level=logging.INFO)
logger: logging.Logger = logging.getLogger(__name__)


class Seller(threading.Thread):

    def __init__(self, semaphore: threading.Semaphore) -> None:
        super().__init__()
        self.sem: threading.Semaphore = semaphore
        self.tickets_sold: int = 0
        logger.info('Seller started work')

    def run(self) -> None:
        global TOTAL_TICKETS
        global PLACES
        global CASH_REGISTERS
        is_running: bool = True
        while is_running:
            self.random_sleep()
            with self.sem:
                if PLACES > 0 and TOTAL_TICKETS <= CASH_REGISTERS:
                    logger.info('CALLING BOSS FOR RESTORE TICKETS')
                    time.sleep(2)
                if TOTAL_TICKETS <= 0:
                    break
                self.tickets_sold += 1
                TOTAL_TICKETS -= 1

                logger.info(f'{self.name} sold one;  {TOTAL_TICKETS} left')
        logger.info(f'Seller {self.name} sold {self.tickets_sold} tickets')

    def random_sleep(self) -> None:
        time.sleep(random.randint(0, 1))


class Boss(threading.Thread):

    def __init__(self, semaphore: threading.Semaphore):
        super().__init__()
        self.sem = semaphore
        logger.info('BOSS started work')


    def run(self):
        global TOTAL_TICKETS
        global PLACES
        global CASH_REGISTERS
        is_running = True
        while is_running:
            with self.sem:
                if PLACES <= 0 and TOTAL_TICKETS <= 0:
                    logger.info('NO PLACES. BOSS COME HOME')
                    break
                if PLACES > 0 and TOTAL_TICKETS <= CASH_REGISTERS:
                    logger.info('Not enought tickets {}'.format(TOTAL_TICKETS))

                    logger.info('boss start add tickets. EMPTY PLACES {}'.format(PLACES))
                    while TOTAL_TICKETS < 10 and PLACES > 0:
                        TOTAL_TICKETS += 1
                        PLACES -= 1
                    logger.info('ENDED ADD. EMPTY PLACES {}. TOTAL TICKETS {}'.format(PLACES, TOTAL_TICKETS))


    def random_sleep(self) -> None:
        time.sleep(random.randint(0, 1))


def main() -> None:
    semaphore: threading.Semaphore = threading.Semaphore()
    sellers: List[Seller] = []
    boss = Boss(semaphore)
    boss.start()
    for _ in range(CASH_REGISTERS):
        seller = Seller(semaphore)
        seller.start()
        sellers.append(seller)

    for seller in sellers:
        seller.join()


if __name__ == '__main__':
    main()
