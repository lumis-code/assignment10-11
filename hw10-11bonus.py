from functools import wraps

def memoized_fibonacci(n: int) -> int:
    cache = {}
    def fib(k):
        if k in cache:
            return cache[k]
        if k <= 1:
            result = k
        else:
            result = fib(k-1) + fib(k-2)
        cache[k] = result
        return result
    return fib(n)

def curry(func, *args):
    def curried(*more_args):
        return func(*args, *more_args)
    return curried

def my_zip(*iterables):
    min_len = min(len(lst) for lst in iterables)
    return list(map(lambda *x: x, *(lst[:min_len] for lst in iterables)))

def caching_decorator(func):
    cache = {}
    @wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    return wrapper

def recursive_flatten(input_list: list) -> list:
    result = []
    for item in input_list:
        if isinstance(item, list):
            result.extend(recursive_flatten(item))
        else:
            result.append(item)
    return result

def check_args(*arg_types):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            if len(args) != len(arg_types):
                raise TypeError(f"{func.__name__} expects {len(arg_types)} arguments, got {len(args)}")
            for i, (a, t) in enumerate(zip(args, arg_types)):
                if not isinstance(a, t):
                    raise TypeError(f"Argument {i+1} of {func.__name__} must be {t}, got {type(a)}")
            return func(*args, **kwargs)
        return wrapper
    return decorator