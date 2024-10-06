"""
Реализуйте endpoint /hello-world/<имя>, который возвращает строку «Привет, <имя>. Хорошей пятницы!».
Вместо хорошей пятницы endpoint должен уметь желать хорошего дня недели в целом, на русском языке.

Пример запроса, сделанного в субботу:

/hello-world/Саша  →  Привет, Саша. Хорошей субботы!
"""
from datetime import datetime

from flask import Flask

app = Flask(__name__)


@app.route('/hello-world/<string:name>')
def hello_world(name: str) -> str:
    weekday_name_tuple = ('понедельника', 'вторника', 'среды', 'четверга', 'пятницы', 'субботы', 'воскресенья')
    day_number =  datetime.today().weekday()

    if day_number in (0, 1, 3, 6):
        day_wish = 'Хорошего'
    else:
        day_wish = 'Хорошей'
    return f'Привет, {name}! {day_wish} {weekday_name_tuple[day_number]}!'


if __name__ == '__main__':
    app.run(debug=True)