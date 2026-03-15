from datetime import date

# In-memory CAC store
daily_cac_store = {}


def get_today_key(user_id: str):
    today = date.today().isoformat()
    return f"{user_id}:{today}"


def get_current_cac(user_id: str):
    key = get_today_key(user_id)
    return daily_cac_store.get(key, 0)


def add_cac(user_id: str, amount: int):
    key = get_today_key(user_id)
    current = daily_cac_store.get(key, 0)
    daily_cac_store[key] = current + amount
    