import os
import datetime
from functools import wraps

# Доработать параметризованный декоратор logger в коде ниже. 
# Должен получиться декоратор, который 
# - записывает в файл дату 
# - время вызова функции
# - имя функции 
# - аргументы, с которыми вызвалась 
# - возвращаемое значение. 
# - путь к файлу должен передаваться в аргументах декоратора. 
# Функция test_2 в коде ниже также должна отработать без ошибок.

def logger(path):
    def _logger(old_function):
        @wraps(old_function)
        def new_function(*args, **kwargs):
            date = datetime.datetime.now().strftime('%Y-%m-%d')
            time = datetime.datetime.now().strftime('%H:%M:%S')
            result = old_function(*args, **kwargs)
            log_string = (f""" Имя функции: {old_function.__name__},  
                        Дата: {date},
                        Время: {time}, 
                        Позиционные аргументы: {args}
                        Именованные аргументы: {kwargs}
                        Результат: {result}\n""")
            with open(path, 'a', encoding='utf-8') as f:
                f.write(log_string)
            return result
        return new_function
    return _logger


def test_2():
    paths = ('log_1.log', 'log_2.log', 'log_3.log')

    for path in paths:
        if os.path.exists(path):
            os.remove(path)

        @logger(path)
        def hello_world():
            return 'Hello World'

        @logger(path)
        def summator(a, b=0):
            return a + b

        @logger(path)
        def div(a, b):
            return a / b

        assert 'Hello World' == hello_world(), "Функция возвращает 'Hello World'"
        result = summator(2, 2)
        assert isinstance(result, int), 'Должно вернуться целое число'
        assert result == 4, '2 + 2 = 4'
        result = div(6, 2)
        assert result == 3, '6 / 2 = 3'
        summator(4.3, b=2.2)

    for path in paths:

        assert os.path.exists(path), f'файл {path} должен существовать'

        with open(path) as log_file:
            log_file_content = log_file.read()

        assert 'summator' in log_file_content, 'должно записаться имя функции'

        for item in (4.3, 2.2, 6.5):
            assert str(item) in log_file_content, f'{item} должен быть записан в файл'


if __name__ == '__main__':
    test_2()
