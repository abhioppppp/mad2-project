import os

basedir = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))


class BaseConfig:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'tma-dev-secret')
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        'sqlite:///' + os.path.join(basedir, 'instance', 'tma.db')
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    CELERY_BROKER_URL = os.environ.get('CELERY_BROKER_URL', 'redis://192.168.1.47/0')
    CELERY_RESULT_BACKEND = os.environ.get('CELERY_RESULT_BACKEND', 'redis://192.168.1.47/1')
    REDIS_URL = os.environ.get('REDIS_URL', 'redis://192.168.1.47/2')
    MAIL_SERVER = os.environ.get('MAIL_SERVER', 'localhost')
    MAIL_PORT = int(os.environ.get('MAIL_PORT', 1025))
    MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS', 'False').lower() in ('1', 'true', 'yes')
    MAIL_USE_SSL = os.environ.get('MAIL_USE_SSL', 'False').lower() in ('1', 'true', 'yes')
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')
    MAIL_DEFAULT_SENDER = os.environ.get('MAIL_DEFAULT_SENDER', 'no-reply@tma.local')
    ADMIN_EMAIL = os.environ.get('ADMIN_EMAIL', 'admin@gmail.com')
    ADMIN_PASSWORD = os.environ.get('ADMIN_PASSWORD', '1234')
    CACHE_TTL = int(os.environ.get('CACHE_TTL', 300))


class DevelopmentConfig(BaseConfig):
    DEBUG = True


def get_config(name='development'):
    if name == 'development':
        return DevelopmentConfig()
    return BaseConfig()
