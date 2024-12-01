import json
import logging
from datetime import datetime

from flask import Flask, request
from logging.handlers import HTTPHandler


from app import app_logger


app = Flask(__name__)

logs_list = []


@app.route('/log', methods=['POST'])
def log():
    """
    Записываем полученные логи которые пришли к нам на сервер
    return: текстовое сообщение об успешной записи, статус код успешной работы

    """

    levelname = request.form.get('levelname')
    name = request.form.get('name')
    log_datetime = datetime.fromtimestamp(float(request.form.get('created')))
    asctime = log_datetime.strftime('%H:%M:%S')
    lineno = request.form.get('lineno')
    msg = request.form.get('msg')

    logs_list.append(f'{levelname} | {name} | {asctime} | {lineno} | {msg}')
    return 'OK', 200



@app.route('/logs', methods=['GET'])
def logs():
    """
    Рендерим список полученных логов
    return: список логов обернутый в тег HTML <pre></pre>
    """


    return f'<pre>{logs_list}</pre>', 200


# TODO запустить сервер

if __name__ == '__main__':
    app.run(debug=True)