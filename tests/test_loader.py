import pytest

from app.loader import load_orders


def test_load_orders_success():
    data = load_orders("data/orders.json")
    assert isinstance(data, (list, dict))


def test_load_orders_not_found(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_orders(str(tmp_path / "nope.json"))


def test_load_orders_malformed(tmp_path):
    p = tmp_path / "bad.json"
    p.write_text("{bad json", encoding="utf-8")
    with pytest.raises(ValueError):
        load_orders(str(p))
