import numbers

import pytest

def test_string_cal():
    pass

from testCal.string_calcul import add
@pytest.mark.parametrize("numbers, expected", [  ("", 0), ("1", 1), ("2", 2),("1,2", 3)])

def test_add(numbers, expected):
    assert add(numbers) == expected