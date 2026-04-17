import hashlib
import json

CACHE = {}

def generate_cache_key(jd_text: str, resume_text: str) -> str:
    combined = jd_text + resume_text
    return hashlib.md5(combined.encode()).hexdigest()

def get_cache(key: str):
    return CACHE.get(key)

def set_cache(key: str, value):
    CACHE[key] = value