import logging.config


logging.config.fileConfig('logging_conf.ini')

logger_root = logging.getLogger('root')
logger_root.error('nsg from root')
logger_appLogger = logging.getLogger('root.appLogger')
logger_appLogger.debug('msg from appLogger')