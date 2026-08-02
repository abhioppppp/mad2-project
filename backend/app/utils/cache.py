import json
import redis
from flask import current_app


def get_cache():
    return redis.from_url(current_app.config['REDIS_URL'])


def make_cache_key(prefix, **params):
    parts = [prefix]
    for key in sorted(params):
        value = params[key] if params[key] is not None else ''
        parts.append(f'{key}={value}')
    return ':'.join(parts)


def set_cached_treks(key, data, ttl=None):
    cache = get_cache()
    cache.set(key, json.dumps(data), ex=ttl or current_app.config.get('CACHE_TTL', 300))


def get_cached_treks(key):
    cache = get_cache()
    value = cache.get(key)
    if not value:
        return None
    return json.loads(value)


def delete_cached_treks(key):
    cache = get_cache()
    cache.delete(key)


def delete_cached_keys(pattern):
    cache = get_cache()
    for key in cache.scan_iter(match=pattern):
        cache.delete(key)
