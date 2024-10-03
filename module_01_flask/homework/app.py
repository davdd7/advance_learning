from datetime import datetime, timedelta
from flask import Flask
import random
import re
import os

app = Flask(__name__)


cars = ['Chevrolet', 'Renault', 'Ford', 'Lada']
cats = ['корниш-рекс', 'русская голубая', 'шотландская вислоухая', 'мейн-кун', 'манчкин']

word_list = []
expression = r'\b(?!\d+\b)\w+\b'
BOOK_DIR = os.path.abspath('war_and_peace.txt')
with open(BOOK_DIR, 'r', encoding='utf-8') as file:
    for i_line in file:
        word_list += re.findall(expression, i_line)

COUNTER = 0


@app.route('/hello_world')
def func_hello_world():
    return 'Привет, мир!'


@app.route('/cars')
def func_cars():
    global cars
    return ', '.join(cars)


@app.route('/cats')
def func_cats():
    global cats
    return random.choice(cats)


@app.route('/get_time/now')
def func_time_now():
    return 'Текущее время: {time}'.format(time=datetime.now().strftime('%H:%M:%S'))


@app.route('/get_time/future')
def func_future_time():
    after_hour = datetime.now() + timedelta(hours=1)
    return ('Точное время через час будет {current_time_after_hour}'.
            format(current_time_after_hour=after_hour.strftime('%H:%M:%S')))


@app.route('/get_random_word')
def func_rand_word():
    global word_list
    return random.choice(word_list)


@app.route('/counter')
def func_counter():
    global COUNTER
    COUNTER += 1
    return str(COUNTER)


if __name__ == '__main__':
    app.run(debug=True)
