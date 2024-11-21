from logger_helper import LevelFileHandler

dict_config = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'base:': {
            'format': '%(levelname)s | %(name)s | %(asctime)s | %(lineno)s | %(message)s',
            'datefmt': '%H:%M:%S'
        }
    },
    'handlers': {
        'base': {
            '()': LevelFileHandler,
            'level': 'DEBUG',
            'formatter': 'base'

        }
    },
    'loggers': {

    }
}