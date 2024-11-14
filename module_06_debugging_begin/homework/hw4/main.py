"""
Ваш коллега, применив JsonAdapter из предыдущей задачи, сохранил логи работы его сайта за сутки
в файле skillbox_json_messages.log. Помогите ему собрать следующие данные:

1. Сколько было сообщений каждого уровня за сутки.
2. В какой час было больше всего логов.
3. Сколько логов уровня CRITICAL было в период с 05:00:00 по 05:20:00.
4. Сколько сообщений содержит слово dog.
5. Какое слово чаще всего встречалось в сообщениях уровня WARNING.
"""
import json
import subprocess
import shlex
import re
from typing import Dict


def task1() -> Dict[str, int]:
    """
    1. Сколько было сообщений каждого уровня за сутки.
    @return: словарь вида {уровень: количество}
    """
    result = {
        'CRITICAL': 0,
        'DEBUG': 0,
        'INFO': 0,
        'WARNING': 0,
        'ERROR': 0
    }
    with open('skillbox_json_messages.log', 'r') as file:
        for i_line in file:
            m = json.loads(i_line[:-1])
            result[m['level']] += 1
    return result


def task2() -> int:
    """
    2. В какой час было больше всего логов.
    @return: час
    """
    hours_error = {
        '00':0, '01': 0, '02':0, '03':0, '04':0, '05':0, '06':0,
        '07':0, '08':0, '09':0, '10':0, '11':0, '12':0, '13':0,
        '14':0, '15':0, '16':0, '17':0, '18':0, '19':0, '20':0,
        '21':0, '22':0, '23':0
    }
    with open('skillbox_json_messages.log', 'r') as file:
        for i_line in file:
            some_json = json.loads(i_line[:-1])
            log_time = some_json['time'][0:2]
            hours_error[log_time] += 1

    max_logs_hour = max(hours_error, key=hours_error.get)

    return int(max_logs_hour)


def task3() -> int:
    """
    3. Сколько логов уровня CRITICAL было в период с 05:00:00 по 05:20:00.
    @return: количество логов
    """
    proc = subprocess.Popen(shlex.split('grep -cE \'"time": "05:(0|1).*"level": "CRITICAL"\' '
                                        'skillbox_json_messages.log'),
                            stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE,
                            text=True)
    stdout, stderr = proc.communicate()
    return int(stdout)



def task4() -> int:
    """
    4. Сколько сообщений содержат слово dog.
    @return: количество сообщений
    """
    proc = subprocess.Popen(shlex.split('grep -cE \'"message":.*dog.*\' '
                                        'skillbox_json_messages.log'),
                            stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE,
                            text=True)
    stdout, stderr = proc.communicate()
    return int(stdout)


def task5() -> str:
    """
    5. Какое слово чаще всего встречалось в сообщениях уровня WARNING.
    @return: слово
    """
    words_dict = dict()

    def upgrade_dict(word):
        if word in words_dict:
            words_dict[word] += 1
        else:
            words_dict[word] = 1

    with open('skillbox_json_messages.log', 'r') as file:
        for i_line in file:
            some_json = json.loads(i_line[:-1])
            if some_json['level'] == 'WARNING':
                words_list = some_json['message'].split()
                for i_word in words_list:
                    upgrade_dict(re.sub(r'\W', '', i_word))


    return max(words_dict, key=words_dict.get)


if __name__ == '__main__':
    tasks = (task1, task2, task3, task4, task5)
    for i, task_fun in enumerate(tasks, 1):
        task_answer = task_fun()
        print(f'{i}. {task_answer}')
