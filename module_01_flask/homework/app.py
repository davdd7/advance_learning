from datetime import datetime, timedelta
from flask import Flask
import random

app = Flask(__name__)


cars = ['Chevrolet', 'Renault', 'Ford', 'Lada']
cats = ['корниш-рекс', 'русская голубая', 'шотландская вислоухая', 'мейн-кун', 'манчкин']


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
def test_function():
    pass


@app.route('/counter')
def test_function():
    pass


if __name__ == '__main__':
    app.run(debug=True)
