"""
Каждый лог содержит в себе метку времени, а значит, правильно организовав логирование,
можно отследить, сколько времени выполняется функция.

Программа, которую вы видите, по умолчанию пишет логи в stdout. Внутри неё есть функция measure_me,
в начале и в конце которой пишется "Enter measure_me" и "Leave measure_me".
Сконфигурируйте логгер, запустите программу, соберите логи и посчитайте среднее время выполнения функции measure_me.
"""
import json
import logging
import random
from typing import List

logger = logging.getLogger(__name__)

class CustomFilter(logging.Filter):
    def filter(self, record):
        return 'measure_me' in record.msg


class ListHandler(logging.Handler):
    def __init__(self):
        super().__init__()
        self.enter_time_msg = []
        self.leave_time_msg = []

    def emit(self, record):
        if 'Enter' in record.msg:

            self.enter_time_msg.append(record.created)
        if 'Leave' in record.msg:

            self.leave_time_msg.append(record.created)


custom_filter = CustomFilter()
list_handler = ListHandler()
logger.addFilter(custom_filter)
logger.addHandler(list_handler)

def function_running_time():
    pass


def get_data_line(sz: int) -> List[int]:
    try:
        logger.debug("Enter get_data_line")
        return [random.randint(-(2 ** 31), 2 ** 31 - 1) for _ in range(sz)]
    finally:
        logger.debug("Leave get_data_line")


def measure_me(nums: List[int]) -> List[List[int]]:
    logger.debug("Enter measure_me")
    results = []
    nums.sort()

    for i in range(len(nums) - 2):
        logger.debug(f"Iteration {i}")
        left = i + 1
        right = len(nums) - 1
        target = 0 - nums[i]
        if i == 0 or nums[i] != nums[i - 1]:
            while left < right:
                s = nums[left] + nums[right]
                if s == target:
                    logger.debug(f"Found {target}")
                    results.append([nums[i], nums[left], nums[right]])
                    logger.debug(
                        f"Appended {[nums[i], nums[left], nums[right]]} to result"
                    )
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1
                    left += 1
                    right -= 1
                elif s < target:
                    logger.debug(f"Increment left (left, right) = {left, right}")
                    left += 1
                else:
                    logger.debug(f"Decrement right (left, right) = {left, right}")

                    right -= 1

    logger.debug("Leave measure_me")

    return results


if __name__ == "__main__":
    logging.basicConfig(level="DEBUG",
                        format='{"%(message)s": %(created)s}')


    for it in range(15):
        data_line = get_data_line(10 ** 3)
        measure_me(data_line)

    diff_list = []

    for mes_enter, mes_leave in zip(list_handler.enter_time_msg, list_handler.leave_time_msg):

        diff = mes_leave - mes_enter
        diff_list.append(diff)

    average_time = sum(diff_list) / len(diff_list)
    print('Average time: {} seconds'.format(round(average_time, 4)))
