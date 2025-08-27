import multiprocessing


workers = 2 * multiprocessing.cpu_count() + 1
worker_class = 'gevent'
worker_connections = 1000
bind = '0.0.0.0:8000'
timeout = 30
keepalive = 2
max_requests = 1000
max_requests_jitter = 50
preload = True

accesslog = '-'
errorlog = '-'
loglevel = 'info'