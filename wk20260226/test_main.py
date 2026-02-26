from main import add, is_even, safe_divide


def test_add():
    assert add(1, 2) == 3


def test_is_even_true():
    assert is_even(4) is True


def test_is_even_false():
    assert is_even(5) is False


def test_safe_divide_normal():
    assert safe_divide(10, 2) == 5


def test_safe_divide_zero():
    assert safe_divide(10, 0) is None
