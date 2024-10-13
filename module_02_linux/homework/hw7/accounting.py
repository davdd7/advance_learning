"""
Реализуйте приложение для учёта финансов, умеющее запоминать, сколько денег было потрачено за день,
а также показывать затраты за отдельный месяц и за целый год.

В программе должно быть три endpoints:

/add/<date>/<int:number> — сохранение информации о совершённой в рублях трате за какой-то день;
/calculate/<int:year> — получение суммарных трат за указанный год;
/calculate/<int:year>/<int:month> — получение суммарных трат за указанные год и месяц.

Дата для /add/ передаётся в формате YYYYMMDD, где YYYY — год, MM — месяц (от 1 до 12), DD — число (от 01 до 31).
Гарантируется, что переданная дата имеет такой формат и она корректна (никаких 31 февраля).
"""

from flask import Flask

app = Flask(__name__)

storage = {}


@app.route("/add/<date>/<int:number>")
def add(date: str, number: int):
    year = 0
    month = 0
    day = 0
    if len(date) == 8:
        year = int(date[:4])
        month = int(date[4:6])
        day = int(date[6:8])
    elif len(date) == 7:
        year = int(date[:4])
        month = int(date[4:5])
        day = int(date[5:7])
        print(year, month, day)
    else:
        raise ValueError('Date must be in format "YYYYMMDD"')

    storage.setdefault(year, {}).setdefault(month, {}).setdefault(day, 0)
    storage[year][month][day] += number
    if 'total' in storage[year][month]:
        storage[year][month]['total'] += number
    else:
        storage[year][month]['total'] = number

    if 'total' in storage[year]:
        storage[year]['total'] += number
    else:
        storage[year]['total'] = number
    print(storage)
    return f'<h2>You ADD new expense in {date}.<h2><h3>Total day expense {storage[year][month][day]} Jumangule</h3>'



@app.route("/calculate/<int:year>")
def calculate_year(year: int):

    return (f'<h2>Total expense at {year}:</h2>'
            f'<h3>{storage.setdefault(year, {'total': 0})['total']} JGL</h3>')


@app.route("/calculate/<int:year>/<int:month>")
def calculate_month(year: int, month: int):
    print(storage)
    print(storage.setdefault(year, {}).setdefault(month, {'total': 0}))
    return (f'<h2>Total expense at {year}-{month}:</h2>'
            f'<h3>{storage.setdefault(year, {}).setdefault(month, {'total': 0})['total']} JGL</h3>')


if __name__ == "__main__":
    app.run(debug=True)
