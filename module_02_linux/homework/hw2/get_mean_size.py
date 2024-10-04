"""
Удобно направлять результат выполнения команды напрямую в программу с помощью конвейера (pipe):

$ ls -l | python3 get_mean_size.py

Напишите функцию get_mean_size, которая на вход принимает результат выполнения команды ls -l,
а возвращает средний размер файла в каталоге.
"""

import sys
from statistics import mean, StatisticsError


def humanistic_format(weight: float) -> str:
    """
    change to human-reading-format
    :param weight: mean-weight
    :return: str
    """
    measure = 'B'
    if weight / 1024 < 1:
        ...
    else:
        weight /= 1024
        measure = 'KiB'
        if weight / 1024 < 1:
            ...
        else:
            weight /= 1024
            measure = 'MiB'
            if weight / 1024 < 1:
                ...
            else:
                weight /= 1024
                measure = 'GiB'
                if weight / 1024 < 1:
                    ...
    return f'Mean-weight = {round(weight, 1)} {measure}'


def get_mean_size(ls_output: list[str]) -> str:
    """
    mean-size from terminal command as sum/count
    :param ls_output: list
    :return: str
    """
    try:
        weight_list = list()
        for i_line in ls_output:
            weight = int(i_line.split()[4])
            weight_list.append(weight)
        return humanistic_format(sum(weight_list) / len(weight_list))

    except ZeroDivisionError:
        return 'Error! Empty directory!'


def get_mean_size_1(ls_output: list[str]) -> str:
    """
    mean-size from terminal command as super-function-mean
    :param ls_output:
    :return:
    """
    try:
        weight_list = list()
        for i_line in ls_output:
            weight_list.append(int(i_line.split()[4]))
        return humanistic_format(float(mean(weight_list)))
    except StatisticsError:
        return 'ERROR! EMPTY DIRECTORY'




if __name__ == '__main__':
    data: list[str] = sys.stdin.readlines()[1:]
    mean_size: str = get_mean_size(data)
    mean_size_1: str = get_mean_size_1(data)
    print(mean_size)
    print(mean_size_1)
