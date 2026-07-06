import pytest
from string_utils import StringUtils

# Инициализируем экземпляр класса для использования в тестах
utils = StringUtils()


# ------ Тесты для метода capitilize ------
@pytest.mark.parametrize("input_string, expected", [
    ("skypro", "Skypro"),          # позитивный: обычная строка
    ("hello world", "Hello world"), # позитивный: строка с пробелом внутри
    ("123", "123"),                # позитивный: цифры как строка
    ("", ""),                      # негативный: пустая строка
    (" ", " "),                    # негативный: строка с пробелом
    ("already", "Already"),        # позитивный: уже с заглавной
])
def test_capitilize(input_string, expected):
    """Тестирование метода capitilize."""
    assert utils.capitilize(input_string) == expected


# ------ Тесты для метода trim ------
@pytest.mark.parametrize("input_string, expected", [
    ("   skypro   ", "skypro"),    # позитивный: пробелы по краям
    ("skypro", "skypro"),          # позитивный: без пробелов
    ("  hello world  ", "hello world"), # позитивный: пробелы по краям
    ("", ""),                      # негативный: пустая строка
    (" ", ""),                     # негативный: строка с пробелом
    ("   ", ""),                   # негативный: несколько пробелов
])
def test_trim(input_string, expected):
    """Тестирование метода trim."""
    assert utils.trim(input_string) == expected


# ------ Тесты для метода contains ------
@pytest.mark.parametrize("input_string, symbol, expected", [
    ("SkyPro", "S", True),         # позитивный: символ есть
    ("SkyPro", "U", False),        # позитивный: символа нет
    ("Hello World", "o", True),    # позитивный: есть символ
    ("", "S", False),              # негативный: пустая строка
    (" ", "S", False),             # негативный: строка с пробелом
    ("123", "2", True),            # позитивный: цифры как строка
    ("04 апреля 2023", "а", True), # позитивный: есть искомая буква
])
def test_contains(input_string, symbol, expected):
    """Тестирование метода contains."""
    assert utils.contains(input_string, symbol) == expected


# ------ Тесты для метода split ------
@pytest.mark.parametrize("input_string, delimiter, expected", [
    ("a b c", " ", ["a", "b", "c"]),           # позитивный: обычный разделитель
    ("a,b,c", ",", ["a", "b", "c"]),           # позитивный: другой разделитель
    ("one two three", " ", ["one", "two", "three"]), # позитивный: несколько слов
    ("", " ", [""]),                           # негативный: пустая строка
    (" ", " ", ["", ""]),                      # негативный: строка с пробелом
    ("a b c", None, ["a", "b", "c"]),          # позитивный: разделитель по умолчанию
    ("", "", [""]),                            # негативный: пустой разделитель
])
def test_split(input_string, delimiter, expected):
    """Тестирование метода split."""
    if delimiter is None:
        assert utils.split(input_string) == expected
    else:
        assert utils.split(input_string, delimiter) == expected
        