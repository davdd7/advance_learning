import logging
import logging.config


from dict_config import dict_config

logging.config.dictConfig(dict_config)

root_logger = logging.getLogger('root')
appLogger = logging.getLogger('root.appLogger')

root_logger.error('hi from root')

appLogger.error('hi from appLogger')