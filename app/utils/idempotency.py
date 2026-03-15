idempotency_store = {}


def generate_key(txn_id: str, user_id: str, merchant_id: str):
    return f"{txn_id}_{user_id}_{merchant_id}"


def get_existing_response(key: str):
    return idempotency_store.get(key)


def save_response(key: str, response):
    idempotency_store[key] = response
