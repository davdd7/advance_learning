"""
Напишите GET-эндпоинт /ps, который принимает на вход аргументы командной строки,
а возвращает результат работы команды ps с этими аргументами.
Входные значения эндпоинт должен принимать в виде списка через аргумент arg.

Например, для исполнения команды ps aux запрос будет следующим:

/ps?arg=a&arg=u&arg=x
"""

from flask import Flask, request
import shlex, subprocess
from typing import List

app = Flask(__name__)


@app.route("/ps", methods=["GET"])
def ps() -> str:
    command_args: List[str] = request.args.getlist('arg', type=str)

    if not command_args:
        return f'You must specify one more command for ps'
    clean_user_input = ''
    for i_elem in command_args:
     clean_user_input += shlex.quote(i_elem)

    if '\'' in clean_user_input:
        return f'ECHO "ps {clean_user_input}"'

    terminal_res = subprocess.run(['ps',clean_user_input], stdout=subprocess.PIPE)

    return f'<pre>{terminal_res.stdout.decode()}</pre>'



if __name__ == "__main__":
    app.run(debug=True)
