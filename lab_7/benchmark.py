"""Reproducible before/after CPU profiling; no fabricated timings."""

import cProfile
import pstats
import random
import time
from pathlib import Path

from analyzer import Event, totals_fast, totals_slow


def fixture_data(size: int, users_count: int) -> tuple[list[Event], list[int]]:
    randomizer = random.Random(42)
    users = list(range(users_count))
    events = [
        Event(randomizer.randrange(users_count), randomizer.randrange(1, 100),
              "purchase")
        for _ in range(size)
    ]
    return events, users


def profile(label: str, function: object, events: list[Event], users: list[int]) -> float:
    assert callable(function)
    profiler = cProfile.Profile()
    start = time.perf_counter()
    profiler.enable()
    result = function(events, users)
    profiler.disable()
    duration = time.perf_counter() - start
    path = Path(__file__).parent / f"{label}.prof"
    profiler.dump_stats(str(path))
    report = Path(__file__).parent / f"{label}.txt"
    with report.open("w", encoding="utf-8") as stream:
        stats = pstats.Stats(profiler, stream=stream)
        stats.strip_dirs().sort_stats("cumulative").print_stats(15)
    print(f"{label}: {duration:.6f}s -> {report.name}")
    return duration


if __name__ == "__main__":
    events, users = fixture_data(size=50_000, users_count=250)
    assert totals_slow(events, users) == totals_fast(events, users)
    baseline = profile("before", totals_slow, events, users)
    optimized = profile("after", totals_fast, events, users)
    if optimized > 0:
        print(f"Speedup: {baseline / optimized:.2f}x")
