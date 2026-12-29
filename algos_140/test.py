import pytest

from main import spin_words


def test_spin_words_00():
    assert spin_words("Welcome"), "emocleW"


def test_spin_words_01():
    assert spin_words("to"), "to"


def test_spin_words_02():
    assert spin_words("CodeWars"), "sraWedoC"


def test_error_spin_words_03():
    with pytest.raises(AttributeError):
        assert spin_words(123), "aaa"


# print(test_spin_words_00())
