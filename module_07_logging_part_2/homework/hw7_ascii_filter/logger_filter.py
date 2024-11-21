import logging


class LoggerASCIIFilter(logging.Filter):
    def filter(self, record):
        msg = record.msg
        return msg.isascii()