import logging.handlers
from datetime import datetime, timedelta

import os


class TimeRotatingFilter(logging.Filter):
    def filter(self, record):
        log_time = datetime.fromtimestamp(record.created)
        return log_time > datetime.now() - timedelta(seconds=10)

