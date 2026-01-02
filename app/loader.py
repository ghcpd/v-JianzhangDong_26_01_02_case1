import json

def load_orders(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data
