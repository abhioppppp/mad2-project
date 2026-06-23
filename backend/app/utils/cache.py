import redis
from flask import current_app


def get_cache():
    return redis.from_url(current_app.config['REDIS_URL'])


def set_cached_treks(key, data, ttl=None):
    cache = get_cache()
    cache.set(key, data, ex=ttl or current_app.config.get('CACHE_TTL', 300))


def get_cached_treks(key):
    cache = get_cache()
    return cache.get(key)
