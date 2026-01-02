from app.utils import safe_divide


def test_safe_divide_normal():
    assert safe_divide(4, 2) == 2.0


def test_safe_divide_zero():
    assert safe_divide(1, 0) == 0.0


def test_safe_divide_bad_type():
    assert safe_divide("a", 2) == 0.0
