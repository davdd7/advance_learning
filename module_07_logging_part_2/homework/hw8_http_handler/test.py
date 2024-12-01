import json
import logging

from flask import Flask, request
from logging.handlers import HTTPHandler


from app import app_logger


app = Flask(__name__)

server_logger = logging.getLogger(__name__)

http_handler = HTTPHandler(host='127.0.0.1:5000', url='/log', method='POST')

http_handler.setLevel('DEBUG')
server_logger.addHandler(http_handler)
server_logger.error('hello world')