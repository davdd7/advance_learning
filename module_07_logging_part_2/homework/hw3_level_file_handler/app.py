import sys
import logging
from utils import string_to_operator, utils_logger
from logger_helper import LevelFileHandler


app_logger = logging.getLogger(__name__)

app_logger.setLevel('DEBUG')

# уровень | логгер | время | номер строки | сообщение

log_formatter = logging.Formatter(fmt='%(levelname)s | '
                                      '%(name)s | %(asctime)s | '
                                      '%(lineno)s | %(message)s',
                                  datefmt='%H:%M:%S')

log_handler = logging.StreamHandler(stream=sys.stdout)
log_handler.setFormatter(log_formatter)
app_logger.addHandler(log_handler)
utils_logger.addHandler(log_handler)

level_log_handler = LevelFileHandler()
level_log_handler.setFormatter(log_formatter)
app_logger.addHandler(level_log_handler)
utils_logger.addHandler(level_log_handler)


def calc(args):
    app_logger.info(f'Arguments: {args}')

    num_1 = args[0]
    operator = args[1]
    num_2 = args[2]

    try:
        num_1 = float(num_1)
    except ValueError as e:
        app_logger.error(f'Error while converting number 1 {e}')

    try:
        num_2 = float(num_2)
    except ValueError as e:
        app_logger.error(f'Error while converting number 2 {e}')

    operator_func = string_to_operator(operator)

    result = operator_func(num_1, num_2)

    app_logger.info(f'Result: {result}')
    app_logger.info(f'{num_1} {operator} {num_2} = {result}')


if __name__ == '__main__':
    # calc(sys.argv[1:])
    calc('2+h')
