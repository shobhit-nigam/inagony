# compare_parallel_prime.py
import time
from math import isqrt
from multiprocessing import Pool, cpu_count

def count_primes_range(lo, hi):
    cnt = 0
    for n in range(max(2, lo), hi):
        r = isqrt(n)
        for d in range(2, r + 1):
            if n % d == 0:
                break
        else:
            cnt += 1
    return cnt

def make_ranges(start, stop, step):
    # [start, stop) split into [start,start+step), [start+step, start+2*step), ...
    ranges = []
    lo = start
    while lo < stop:
        hi = min(lo + step, stop)
        ranges.append((lo, hi))
        lo = hi
    return ranges

# [start, start+step].    [start+step, start+2*step]...... 

def run_sequential(ranges):
    t0 = time.perf_counter()
    total = 0
    for lo, hi in ranges:
        total += count_primes_range(lo, hi)
    return total, time.perf_counter() - t0

def run_multiprocessing(ranges, procs=None, chunksize=None):
    if procs is None:
        procs = min(cpu_count(), len(ranges))
    if chunksize is None:
        # A decent heuristic: a few chunks per process
        chunksize = max(1, len(ranges) // (procs * 4))
    t0 = time.perf_counter()
    with Pool(processes=procs) as pool:
        # map expects a function of one arg; adapt by packing/unpacking
        total = sum(pool.starmap(count_primes_range, ranges, chunksize=chunksize))
    return total, time.perf_counter() - t0

if __name__ == "__main__":
    # Try a SMALL case first (likely favors sequential)
    small_ranges = make_ranges(100_000, 220_000, 30_000)  # 4 chunks like your test
    total, t = run_sequential(small_ranges)
    print(f"[SMALL] Sequential:     primes={total}  time={t:.2f}s")
    total, t = run_multiprocessing(small_ranges)
    print(f"[SMALL] Multiprocessing: primes={total}  time={t:.2f}s\n")

    # Now a MEDIUM case (should start favoring processes)
    medium_ranges = make_ranges(100_000, 1_000_000, 50_000)  # 18 chunks
    total, t = run_sequential(medium_ranges)
    print(f"[MED]   Sequential:     primes={total}  time={t:.2f}s")
    total, t = run_multiprocessing(medium_ranges)
    print(f"[MED]   Multiprocessing: primes={total}  time={t:.2f}s\n")

    # And a LARGE case (clearly favors processes on multi-core CPUs)
    large_ranges = make_ranges(100_000, 2_000_000, 50_000)  # 38 chunks
    total, t = run_sequential(large_ranges)
    print(f"[LARGE] Sequential:     primes={total}  time={t:.2f}s")
    total, t = run_multiprocessing(large_ranges)
    print(f"[LARGE] Multiprocessing: primes={total}  time={t:.2f}s")
