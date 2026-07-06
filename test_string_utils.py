import pytest
from string_utils import StringUtils

utils = StringUtils()


# ------ Тесты для метода capitilize ------
@pytest.mark.parametrize("input_string, expected", [
    ("skypro", "Skypro"),
    ("hello world", "Hello world"),
    ("123", "123"),
    ("", ""),
    (" ", " "),
    ("already", "Already"),
])
def test_capitilize(input_string, expected):
    assert utils.capitilize(input_string) == expected


# ------ Тесты для метода trim ------
@pytest.mark.parametrize("input_string, expected", [
    ("   skypro   ", "skypro"),
    ("skypro", "skypro"),
    ("  hello world  ", "hello world"),
    ("", ""),
    (" ", ""),
    ("   ", ""),
])
def test_trim(input_string, expected):
    assert utils.trim(input_string) == expected


# ------ Тесты для метода contains ------
@pytest.mark.parametrize("input_string, symbol, expected", [
    ("SkyPro", "S", True),
    ("SkyPro", "U", False),
    ("Hello World", "o", True),
    ("", "S", False),
    (" ", "S", False),
    ("123", "2", True),
    ("04 апреля 2023", "а", True),
])
def test_contains(input_string, symbol, expected):
    assert utils.contains(input_string, symbol) == expected


# ------ Тесты для метода split (позитивные) ------
@pytest.mark.parametrize("input_string, delimiter, expected", [
    ("a b c", " ", ["a", "b", "c"]),
    ("a,b,c", ",", ["a", "b", "c"]),
    ("one two three", " ", ["one", "two", "three"]),
    ("", " ", [""]),
    (" ", " ", ["", ""]),
    ("a b c", None, ["a", "b", "c"]),
])
def test_split(input_string, delimiter, expected):
    if delimiter is None:
        assert utils.split(input_string) == expected
    else:
        assert utils.split(input_string, delimiter) == expected


# ------ Негативный тест для метода split с пустым разделителем ------
def test_split_empty_delimiter():
    with pytest.raises(ValueError):
        utils.split("", "")