import pytest

from main import is_sorted_and_how


def test_is_sorted_and_how_00():
    assert is_sorted_and_how([1, 2]), 'yes, ascending'


def test_is_sorted_and_how_01():
    assert is_sorted_and_how([15, 7, 3, -8]), 'yes, descending'


def test_is_sorted_and_how_02():
    assert is_sorted_and_how([4, 2, 30]), 'no'


def test_error_is_sorted_and_how_03():
    with pytest.raises(TypeError):
        assert is_sorted_and_how(123, 123) == 'aaa'
