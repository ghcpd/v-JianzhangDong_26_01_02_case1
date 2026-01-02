import json

def load_orders(path):
    f = open(path, "r", encoding="utf-8")
    data = json.load(f)
    f.close()
    return data
