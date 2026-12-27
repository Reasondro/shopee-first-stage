import csv
import sys
from collections.abc import Iterator
from pathlib import Path

def rows(path: Path) -> Iterator[dict[str,str]] :
    with open(path,"r", encoding="utf-8") as file:
        yield from csv.DictReader(
            file,
        )

def peak_memory_mb() -> float:
    if sys.platform == "win32": # ? for windows
        import psutil
        return psutil.Process().memory_info().peak_wset / 1024**2
    import resource # ? for linux/mac

    peak:int = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return peak / (1024**2 if sys.platform == "darwin" else 1024)
