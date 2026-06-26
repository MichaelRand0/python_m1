from pathlib import Path
from typing import Generator, Iterator

def read_lines(path: str) -> Iterator[str]:
    file = Path(path)
    with file.open("r") as f:
        for line in f:
            yield line

def filter_by_type(lines: Iterator[str], log_type: str) -> Iterator[str]:
    for line in lines:
        if f"] {log_type} |" in line:
            yield line

def take(gen: Iterator[str], n: int) -> Iterator[str]:
    for _ in range(n):
        yield next(gen)

result = take(filter_by_type(read_lines("generators/log.txt"), "AUTH_ERROR"), 3)