"""
Реализуйте endpoint, который показывает превью файла, принимая на вход два параметра: SIZE (int) и RELATIVE_PATH —
и возвращая первые SIZE символов файла по указанному в RELATIVE_PATH пути.

Endpoint должен вернуть страницу с двумя строками.
В первой строке будет содержаться информация о файле: его абсолютный путь и размер файла в символах,
а во второй строке — первые SIZE символов из файла:

<abs_path> <result_size><br>
<result_text>

где abs_path — написанный жирным абсолютный путь до файла;
result_text — первые SIZE символов файла;
result_size — длина result_text в символах.

Перенос строки осуществляется с помощью HTML-тега <br>.

Пример:

/head_file/8/docs/simple.txt
/home/user/module_2/docs/simple.txt 8
hello wo

/head_file/12/docs/simple.txt
/home/user/module_2/docs/simple.txt 12
hello world!
"""
import os
import sys


from flask import Flask


app = Flask(__name__)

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
    return f'{round(weight, 1)} {measure}'


@app.route("/head_file/<int:size>/<path:relative_path>")
def head_file(size: int, relative_path: str):

    with open(relative_path, 'r', encoding='utf-8') as file:
        file_size = sys.getsizeof(file)
        rode_file = file.read(size)

    return f'<i>{os.path.abspath(relative_path)}</i> <b>{humanistic_format(file_size)}</b><br><h3>Content:</h3> {rode_file}'




if __name__ == "__main__":
    app.run(debug=True)
