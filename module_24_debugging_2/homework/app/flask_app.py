import time
import random

from flask import Flask
from prometheus_flask_exporter import PrometheusMetrics


app = Flask(__name__)
metrics = PrometheusMetrics(app)

metrics.info('app_info', 'Application info')


@app.route('/one')
@metrics.counter('route_one', 'counter of route_one', labels={'status': lambda r: r.status_code})
def one():
    time.sleep(random.random())
    return random.choice((('OK', 200), ('ERROR', 500)))

@app.route('/two')
def two():
    time.sleep(random.random())
    return 'two OK', 200

@app.route('/three')
def three():
    time.sleep(random.random())
    return 'three OK', 200

@app.route('/four')
def four():
    time.sleep(random.random())
    return 'four OK', 200

@app.route('/error')
def error():
    a = 1/0
    return 'oops', 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, threaded=True)