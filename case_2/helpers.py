import csv
from collections.abc import Iterator
from pathlib import Path
import resource

def rows(path: str) -> Iterator[dict[str,str]] :
    with open(path,'r', encoding='utf-8') as file:
        yield from csv.DictReader(
            file,
        ) # ? one row at a time

def peak_memory_mb() -> float:
    # ? ru_maxrss is the process's peak resident memory; divide by 1024 to convert KiB to MiB (on Linux).
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
