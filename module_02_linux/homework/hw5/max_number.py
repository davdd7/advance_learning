"""
Реализуйте endpoint, начинающийся с /max_number, в который можно передать список чисел, разделённых слешем /.
Endpoint должен вернуть текст «Максимальное переданное число {number}»,
где number — выделенное курсивом наибольшее из переданных чисел.

Примеры:

/max_number/10/2/9/1
Максимальное число: 10

/max_number/1/1/1/1/1/1/1/2
Максимальное число: 2

"""

from flask import Flask

app = Flask(__name__)


@app.route("/max_number/<path:numbers>")
def max_number(numbers: str):
    numbers_string_list = numbers.split('/')
    numbers_list = list()
    errors = ''
    count = 0
    for i_number in numbers_string_list:
        count += 1
        try:
            if '.' in i_number:
                numbers_list.append(float(i_number))
            else:
                numbers_list.append(int(i_number))
        except ValueError:
            errors += f'Error in {count} par. "{i_number}" is not number<br>'
    if len(numbers_list) != 0:
        return f'{errors}<br>Maximum number -- {max(numbers_list)}'
    else:
        return errors



if __name__ == "__main__":
    app.run(debug=True)
