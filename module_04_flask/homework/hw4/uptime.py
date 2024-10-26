"""
Напишите GET-эндпоинт /uptime, который в ответ на запрос будет выводить строку вида f"Current uptime is {UPTIME}",
где UPTIME — uptime системы (показатель того, как долго текущая система не перезагружалась).

Сделать это можно с помощью команды uptime.
"""

from flask import Flask
import subprocess

app = Flask(__name__)


@app.route("/uptime", methods=['GET'])
def uptime() -> str:
    terminal_res_b = subprocess.run(['uptime'], stdout=subprocess.PIPE)

    terminal_res_decode = terminal_res_b.stdout.decode()

    result = terminal_res_decode.split()
    return f'Working time: {result[2][:-1]}'

    ...


if __name__ == '__main__':
    app.run(debug=True)
