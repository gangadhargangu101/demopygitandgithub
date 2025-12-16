import pytest


def add(a,b):
    return a+b

@pytest.mark.parametrize("a,b,expected",[(1,2,3),(2,3,5)])
def test_add(a,b,expected):
    result = a + b
    print(f"{a} + {b} = {result}")
    assert result == expected
