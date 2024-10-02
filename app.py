from flask import Flask


app = Flask(__name__)

counter = 0

@app.route('/hello_world')
def hello_world():
    return 'Привет, мир!'

@app.route('/hello')
def hello_world_counter():
    global counter
    counter += 1
    return 'Привет, мир! ' + str(counter) + ' раз'


@app.route('/good')
def good():

    return 'Very GOOD COMMITED'