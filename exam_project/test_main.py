#test_main.py
from main import add_numbers, reverse_string, is_valid_email


def test_add_numbers():
    assert add_numbers(2, 3) == 5
    assert add_numbers(-1, 1) == 0
    assert add_numbers(2.5, 0.5) == 3.0


def test_reverse_string():
    assert reverse_string("abc") == "cba"
    assert reverse_string("") == ""
    assert reverse_string("racecar") == "racecar"


def test_is_valid_email_good():
    assert is_valid_email("test@example.com")
    assert is_valid_email("user.name+tag@sub.domain.org")


def test_is_valid_email_bad():
    assert not is_valid_email("no-at-symbol.com")
    assert not is_valid_email("no-dot@domain")
    assert not is_valid_email("space @example.com")
    assert not is_valid_email("@nodomain")
    assert not is_valid_email("nolocal@")
