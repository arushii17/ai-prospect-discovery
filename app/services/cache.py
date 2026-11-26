
import time

# In-memory cache
_cache = {}

# Cache lifetime: 30 minutes
CACHE_TTL = 1800


def get_cached_result(key: str):
    cached = _cache.get(key)

    if not cached:
        return None

    result, timestamp = cached

    if time.time() - timestamp > CACHE_TTL:
        del _cache[key]
        return None

    return result


def set_cached_result(key: str, value):
    _cache[key] = (value, time.time())
