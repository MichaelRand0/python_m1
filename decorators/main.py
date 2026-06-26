from functools import wraps
from asyncio import get_running_loop, run, sleep
from inspect import iscoroutinefunction
from types import FunctionType
from time import perf_counter
import random

def log_call(func: FunctionType):
    @wraps(func)
    def wrapper(*args, **kwargs):
        name = func.__name__
        print(f"calling {name} with args: args={list(args)} kwargs={kwargs}")
        return func(*args, **kwargs)
    return wrapper

@log_call
def greet(name: str, age: int):
    print(f"Hi! My name is: {name}, age: {age}")

# greet("Michael", 23)


def timer(func: FunctionType):
    @wraps(func)
    async def async_wrapper(*args, **kwargs):
        loop = get_running_loop()
        start = loop.time()
        result = await func(*args, **kwargs)
        elapsed = loop.time() - start
        print(f"[TIMER] {func.__name__} took {elapsed:.6f}s")
        return result
    def sync_wrapper(*args, **kwargs):
        start = perf_counter()
        result = func(*args, **kwargs)
        elapsed = perf_counter() - start
        print(f"[TIMER] {func.__name__} took {elapsed:.6f}s")
        return result

    return async_wrapper if iscoroutinefunction(func) else sync_wrapper

@timer
async def greet_v2():
    await sleep(1)
    print("HI!")


def repeat(times: int):
    def decorator(func: FunctionType):
        @wraps(func)
        def wrapper(*args, **kwargs):
            errors:int = 0
            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except ValueError as e:
                    errors += 1
                    print(f"[RETRY] attempt {errors}/{times} failed: {e}")
                    if errors == times:
                        raise e
        
        return wrapper
    return decorator

@timer
@repeat(times=3)
@log_call
def unstable_function(x: int) -> int:
    if random.random() < 0.7:
        raise ValueError("Random failure")
    else:
        result = x * 2
        print(f"result: {result}")
    return result

result = unstable_function(x=23)

print(f"RESULT!!: {result}")