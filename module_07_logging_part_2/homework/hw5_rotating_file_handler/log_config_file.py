import sys

from logger_helper import LevelFileHandler

dict_config = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'base': {
            'format': '%(levelname)s | %(name)s | %(asctime)s | %(lineno)s | %(message)s',
            'datefmt': '%H:%M:%S'
        }
    },
    'handlers': {
        'level_file_handler': {
            '()': LevelFileHandler,
            'level': 'DEBUG',
            'formatter': 'base'

        },
        'stream_handler_to_stdout': {
            'class': 'logging.StreamHandler',
            'level': 'DEBUG',
            'formatter': 'base',
            'stream': sys.stdout
        },
        'rotating_file_haandler': {
            'class': 'logging.handlers.TimedRotatingFileHandler',
            'level': 'INFO',
            'formatter': 'base',
            'filename': 'INFO.log',
            'when': 'S',
            'interval': 10,
            'backupCount': 0
        }

    },
    'loggers': {
        'app_logger': {
            'level': 'DEBUG',
            'handlers': ['stream_handler_to_stdout', 'level_file_handler']
        },
        'utils_logger': {
            'level': 'DEBUG',
            'handlers': ['stream_handler_to_stdout', 'level_file_handler', 'rotating_file_handler']
        }

    }
}