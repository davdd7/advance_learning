"""
Напишите эндпоинт, который принимает на вход код на Python (строка)
и тайм-аут в секундах (положительное число не больше 30).
Пользователю возвращается результат работы программы, а если время, отведённое на выполнение кода, истекло,
то процесс завершается, после чего отправляется сообщение о том, что исполнение кода не уложилось в данное время.
"""
import subprocess
import shlex


from flask import Flask
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField
from wtforms.validators import InputRequired, NumberRange
from wtforms.widgets.core import RangeInput

app = Flask(__name__)


class CodeForm(FlaskForm):
    code = StringField(validators=[InputRequired()])
    timeout = IntegerField(validators=[NumberRange(min=1, max=30)])


def run_python_code_in_subproccess(code: str, timeout: int):
    proc_code = 'prlimit --nproc=1:1 python -c \'' + code +'\' '
    process = subprocess.Popen(shlex.split(proc_code),
                               stdout=subprocess.PIPE,
                               stderr=subprocess.PIPE)
    try:
        stdout, stderr = process.communicate(timeout=timeout)


        return stdout, stderr

    except subprocess.TimeoutExpired:
        process.kill()

        return


@app.route('/run_code', methods=['POST'])
def run_code():
    form = CodeForm()

    if form.validate_on_submit():
        code, timeout = form.code.data, form.timeout.data

        if run_python_code_in_subproccess(code, timeout):
            stdout, stderr = run_python_code_in_subproccess(code, timeout)

            return f'<h1>STDOUT:</h1>{stdout.decode()}<h1>STDERR:</h1>{stderr.decode()}', 200
        else:
            return '<h1>ERROR! TIMEOUT!</h1>', 400




if __name__ == '__main__':
    app.config['WTF_CSRF_ENABLED'] = False
    app.run(debug=True)
