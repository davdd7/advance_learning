import logging
import sys
from logging import basicConfig, LogRecord


class LevelFileHandler(logging.Handler):
    def __init__(self):
        super().__init__()

    def emit(self, record: LogRecord):
        log_logger_name = record.name
        log_level_name = record.levelname
        message = self.format(record)
        with open(f'{log_logger_name.lower()}_{log_level_name.lower()}.log', 'a') as file:
            file.write(message + '\n')




# Я не понял, для чего эта функция. HELP ME PLEASE!
def get_logger(name):
    ...
    return logger

if __name__ == '__main__':
    ...