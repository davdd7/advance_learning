import configparser


def ini_to_dict(ini_fille_path):
    config = configparser.ConfigParser()
    config.read(ini_fille_path)

    print(config.sections())

ini_to_dict('logging_conf.ini')