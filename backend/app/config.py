import os

basedir = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))


class BaseConfig:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'tma-dev-secret')
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        'sqlite:///' + os.path.join(basedir, 'instance', 'tma.db')
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    CELERY_BROKER_URL = os.environ.get('CELERY_BROKER_URL', 'redis://10.115.86.209:6379/0')
    CELERY_RESULT_BACKEND = os.environ.get('CELERY_RESULT_BACKEND', 'redis://10.115.86.209:6379/1')
    REDIS_URL = os.environ.get('REDIS_URL', 'redis://10.115.86.209:6379/2')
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
