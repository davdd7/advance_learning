import sys
import logging
import logging.config

import logging_tree.format
from logging_tree import printout


from utils import string_to_operator
from log_config_file  import dict_config


logging.config.dictConfig(dict_config)

app_logger = logging.getLogger('app_logger')



def calc(args):
    app_logger.info(f'Arguments: {args}')

    app_logger.info('below is not displayed')
    app_logger.info('йцукен')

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
    calc('2+3')
    printout()
    with open('logging_tree.txt', 'w') as fi:
        fi.write(logging_tree.format.build_description())
