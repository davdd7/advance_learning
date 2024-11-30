import configparser


def ini_to_dict(ini_fille_path):
    config = configparser.ConfigParser(interpolation=configparser.ExtendedInterpolation())
    config.read(ini_fille_path)
    for sect in config.sections():
        print(sect)
        print(config.items(sect))

    result = {
        section: dict(
            config.items(section)
        ) for section in config.sections()
    }

    return result


print(ini_to_dict('logging_conf_2.ini'))