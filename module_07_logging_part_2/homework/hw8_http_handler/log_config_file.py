import sys

from logger_helper import LevelFileHandler
from logger_filter import LoggerASCIIFilter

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
            'stream': sys.stdout,
            'filters': ['custom_filter']
        },
        'rotating_file_handler': {
            'class': 'logging.handlers.TimedRotatingFileHandler',
            'level': 'INFO',
            'formatter': 'base',
            'filename': 'info.log',
            'when': 'H',
            'interval': 10,
            'backupCount': 0
        },
        'http_handler': {
            'class': 'logging.handlers.HTTPHandler',
            'level': 'DEBUG',
            'host': '127.0.0.1:5000',
            'url': '/log',
            'method': 'POST'
        }

    },
    'loggers': {
        'app_logger': {
            'level': 'DEBUG',
            'handlers': ['stream_handler_to_stdout', 'level_file_handler', 'http_handler']
        },
        'utils_logger': {
            'level': 'DEBUG',
            'handlers': ['stream_handler_to_stdout', 'level_file_handler',
                         'rotating_file_handler', 'http_handler']
        }

    },
    'filters': {
        'custom_filter': {
            '()': LoggerASCIIFilter
        }
    }
}