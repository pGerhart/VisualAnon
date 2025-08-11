# /src/config.py
from sec_config import mongo_username, mongo_password

mongo_url = 'localhost'
mongo_port = 27017

mongo_conn_string = f'mongodb://{mongo_url}:{mongo_port}/?connect=false'

matching_color = 'rgb(98, 175, 15)'
matching_color_rgb = (98, 175, 15)
not_matching_color = 'rgb(95, 95, 95)'
not_matching_color_rgb = (95, 95, 95)
contrast_colors = [matching_color, not_matching_color]
world_population = 7753000000


class Development(object):
    """
    Development environment configuration
    """
    DEBUG = True
    TESTING = False


class Production(object):
    """
    Production environment configurations
    """
    DEBUG = False
    TESTING = False


app_config = {
    'development': Development,
    'production': Production
}
