class StringUtils:
    def capitilize(self, string: str) -> str:
        """Принимает на вход текст, делает первую букву заглавной
        и возвращает этот же текст.
        Пример: `capitilize("skypro") -> "Skypro"`."""
        return string.capitalize()

    def trim(self, string: str) -> str:
        """Принимает на вход текст и удаляет все пробелы в начале и конце строки.
        Пример: `trim("   skypro   ") -> "skypro"`."""
        return string.strip()

    def contains(self, string: str, symbol: str) -> bool:
        """Возвращает `True`, если строка содержит искомый символ и `False` — если нет.
        Пример: `contains("SkyPro", "S") -> True`."""
        return symbol in string

    def split(self, string: str, delimiter: str = " ") -> list:
        """Разбивает строку по разделителю и возвращает список строк.
        Пример: `split("a b c", " ") -> ["a", "b", "c"]`."""
        return string.split(delimiter)
        