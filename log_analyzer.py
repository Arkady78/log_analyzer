import os
import sys
from itertools import count

def get_args() -> list[str]:
    """
    Функция проверяет:
    — наличие 2 аргументов командной строки,
    — что первый аргумент - валидный путь к файлу.
    При отсутствии ошибок возвращает путь к файлу, полученный из аргумента командной строки, и поисковую строку.
    """
    if len(args := sys.argv) != 3:
        sys.stderr.write(
            f"Ошибка: В качестве аргументов файла '{args[0]}' должны быть указаны 2 аргумента:\n- путь к файлу,\n- поисковая строка (в кавычках, если в ней есть пробелы).\n")
        sys.exit(1)
    if not (os.path.exists(args[1]) and os.path.isfile(args[1])):
        print(f"Ошибка: Первым аргументом файла '{args[0]}' должен быть указан валидный путь к файлу.")
        sys.exit(2)
    return args[1:]

def get_lines_in_file_with_keyword(filename, keyword) -> None:
    """
    Функция в файле с именем filename, ищет строки, содержащие выражение из keyword, и выводит их на экран
    """
    c = count(1)
    with open(filename, encoding="utf-8") as file:
        try:
            for line in file:
                if keyword.lower() in line.lower():
                    sys.stdout.write(f"{next(c)}: {line.strip()}\n")
        except Exception as e:
            sys.stderr.write(f"Ошибка: {e}")

if __name__ == '__main__':
    get_lines_in_file_with_keyword(*get_args())
