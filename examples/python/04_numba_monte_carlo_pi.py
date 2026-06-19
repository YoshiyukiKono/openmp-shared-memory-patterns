import time
import numpy as np
from numba import njit, prange

@njit(parallel=True)
def count_inside(xs, ys):
    count = 0
    for i in prange(xs.size):
        if xs[i] * xs[i] + ys[i] * ys[i] <= 1.0:
            count += 1
    return count

def main():
    n = 10_000_000
    rng = np.random.default_rng(42)
    xs = rng.random(n)
    ys = rng.random(n)

    print("[numba parallel] Monte Carlo pi")
    count_inside(xs[:10], ys[:10])  # compile

    t0 = time.perf_counter()
    inside = count_inside(xs, ys)
    t1 = time.perf_counter()

    pi = 4.0 * inside / n
    print(f"n={n}")
    print(f"inside={inside}")
    print(f"pi≈{pi}")
    print(f"elapsed={t1 - t0:.3f}s")

if __name__ == "__main__":
    main()
