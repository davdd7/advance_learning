"""
С помощью команды ps можно посмотреть список запущенных процессов.
С флагами aux эта команда выведет информацию обо всех процессах, запущенных в системе.

Запустите эту команду и сохраните выданный результат в файл:

$ ps aux > output_file.txt

Столбец RSS показывает информацию о потребляемой памяти в байтах.

Напишите функцию get_summary_rss, которая на вход принимает путь до файла с результатом выполнения команды ps aux,
а возвращает суммарный объём потребляемой памяти в человекочитаемом формате.
Это означает, что ответ надо перевести в байты, килобайты, мегабайты и так далее.
"""
from typing import Tuple


def get_summary_rss(ps_output_file_path: str) -> str:
    """
    get rss summary from text file
    :param ps_output_file_path: file path
    :return: str info
    """
    weight: int = 0
    measure_list: Tuple[str, str, str, str, str] = ('B', 'KiB', 'MB', 'GiB', 'TB')
    with open(ps_output_file_path, 'r') as file:
        lines = file.readlines()[1:]

        for i_line in lines:
            line_list = i_line.split()
            weight += int(line_list[5])

    measure_count = 0
    while weight > 1024:
        measure_count += 1
        weight /= 1024


    return f'Memory load = {round(weight, 1)} {measure_list[measure_count]}'


if __name__ == '__main__':
    path: str = 'output_file.txt'
    summary_rss: str = get_summary_rss(path)
    print(summary_rss)
