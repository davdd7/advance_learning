import configparser
import logging
from logging.config import dictConfig
import sys

# Создаем объект ConfigParser и читаем файл
config = configparser.ConfigParser()
config.read('logging_conf_2.ini')  # Укажите имя вашего INI-файла

# Формируем словарь для dictConfig
log_config = {
    'version': 1,
    'disable_existing_loggers': False,
    'loggers': {},
    'handlers': {},
    'formatters': {}
}

# Добавляем логеры

for logger in config['loggers']['keys'].split(','):
    logger_name = logger.strip()
    log_config['loggers'][logger_name] = {
        'level': config[f'logger_{logger_name}']['level'],
        'handlers': config[f'logger_{logger_name}']['handlers'].split(','),
        'propagate': config[f'logger_{logger_name}'].getboolean('propagate', 0)
    }

# Добавляем обработчики
for handler in config['handlers']['keys'].split(','):
    handler_name = handler.strip()
    log_config['handlers'][handler_name] = {
        'class': config[f'handler_{handler_name}']['class'],
        'level': config[f'handler_{handler_name}']['level'],
        'formatter': config[f'handler_{handler_name}']['formatter'],
        'args': eval(config[f'handler_{handler_name}']['args'])  # Важно: убедитесь, что это безопасно!
    }

# Добавляем форматтеры
for formatter in config['formatters']['keys'].split(','):
    formatter_name = formatter.strip()
    log_config['formatters'][formatter_name] = {
        'format': config[f'formatter_{formatter_name}']['format'],
        'datefmt': config[f'formatter_{formatter_name}'].get('datefmt', None)
    }

# Настраиваем логирование
dictConfig(log_config)

# Пример логирования
logger = logging.getLogger('appLogger')
logger.debug('This is a debug message.')