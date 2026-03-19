from functools import reduce, wraps
import time

def operation(func, x: int, y: int) -> int:
    return func(x, y)

def my_map(func, my_list: list) -> list:
    return [func(x) for x in my_list]

def filter_even_numbers(numbers: list) -> list:
    return list(filter(lambda x: x % 2 != 0, numbers))

def recursive_factorial(n: int) -> int:
    if n <= 1:
        return 1
    return n * recursive_factorial(n - 1)

def timeit_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Time taken by '{func.__name__}': {end - start:.6f} seconds")
        return result
    return wrapper

def compose(*funcs):
    def composed(x):
        for f in reversed(funcs):
            x = f(x)
        return x
    return composed

def partial(func, *args):
    def wrapper(*more_args):
        return func(*args, *more_args)
    return wrapper

def factorial_reduce(n: int) -> int:
    return reduce(lambda x, y: x * y, range(1, n+1), 1)

def memoize(func):
    cache = {}
    @wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    return wrapper

def my_reduce(func, iterable, initializer=None):
    it = iter(iterable)
    if initializer is None:
        value = next(it)
    else:
        value = initializer
    for x in it:
        value = func(value, x)
    return value

def sort_by_last_letter(words: list) -> list:
    return sorted(words, key=lambda x: x[-1])

def recursive_reverse(my_list: list) -> list:
    if not my_list:
        return []
    return [my_list[-1]] + recursive_reverse(my_list[:-1])

def count_calls(func):
    count = 0
    @wraps(func)
    def wrapper(*args, **kwargs):
        nonlocal count
        count += 1
        print(f"'{func.__name__}' was called {count} times.")
        return func(*args, **kwargs)
    return wrapper

def find_max(numbers: list) -> int:
    return reduce(lambda x, y: x if x > y else y, numbers)

def remove_elements(my_list: list, element) -> list:
    return list(filter(lambda x: x != element, my_list))

def repeat(n: int):
    def repeater(s: str):
        return s * n
    return repeater

def recursive_sum(my_list: list) -> int:
    if not my_list:
        return 0
    return my_list[0] + recursive_sum(my_list[1:])

def add_two_lists(list1: list, list2: list) -> list:
    return list(map(lambda x, y: x + y, list1, list2))