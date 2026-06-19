import os
import time
import numpy as np
from numba import njit, prange, get_num_threads

@njit(parallel=True)
def parallel_sum(a):
    total = 0.0
    for i in prange(a.size):
        total += a[i]
    return total

def main():
    n = 50_000_000
    a = np.ones(n, dtype=np.float64)

    print("[numba parallel] parallel sum")
    print(f"NUMBA_NUM_THREADS={os.environ.get('NUMBA_NUM_THREADS', '(default)')}")

    # compile
    parallel_sum(a[:10])

    t0 = time.perf_counter()
    result = parallel_sum(a)
    t1 = time.perf_counter()

    print(f"numba_threads={get_num_threads()}")
    print(f"n={n}")
    print(f"result={result}")
    print(f"elapsed={t1 - t0:.3f}s")

if __name__ == "__main__":
    main()
