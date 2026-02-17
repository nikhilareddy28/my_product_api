import json
from src.config import redis_client, CACHE_TTL_SECONDS


def get_product_from_cache(product_id: str):
    try:
        data = redis_client.get(f"product:{product_id}")
        if data:
            return json.loads(data)
        return None
    except Exception as e:
        print("Redis error:", e)
        return None


def set_product_in_cache(product: dict):
    try:
        redis_client.setex(
            f"product:{product['id']}",
            CACHE_TTL_SECONDS,
            json.dumps(product)
        )
    except Exception as e:
        print("Redis error:", e)


def invalidate_product_cache(product_id: str):
    try:
        redis_client.delete(f"product:{product_id}")
    except Exception as e:
        print("Redis error:", e)
