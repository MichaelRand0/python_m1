from typing import Iterator

def fibonacci() -> Iterator[int]:
    a = 0
    b = 1
    while True:
        yield a
        a, b = b, a + b

def take(gen: Iterator[int], n: int) -> Iterator[int]:
    for _ in range(n):
        yield next(gen)

nums = take(fibonacci(), 12)

print(f"nums: {list(nums)}")