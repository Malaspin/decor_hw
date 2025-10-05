from functools import wraps
import datetime

def logger(old_function):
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
        with open('main.log', 'a', encoding='utf-8') as f:
            f.write(log_string)
        return result
    return new_function

def logger2(path):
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