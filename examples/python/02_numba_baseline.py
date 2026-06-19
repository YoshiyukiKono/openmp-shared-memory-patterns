import time
from numba import njit

@njit
def sum_squares(n: int) -> int:
    total = 0
    for i in range(n):
        total += i * i
    return total

def main():
    n = 100_000_000

    print("[numba njit] sum_squares")
    print("first call includes compilation")
    t0 = time.perf_counter()
    result = sum_squares(n)
    t1 = time.perf_counter()

    print("second call measures compiled execution")
    t2 = time.perf_counter()
    result = sum_squares(n)
    t3 = time.perf_counter()

    print(f"n={n}")
    print(f"result={result}")
    print(f"first_elapsed={t1 - t0:.3f}s")
    print(f"second_elapsed={t3 - t2:.3f}s")

if __name__ == "__main__":
    main()
