import time
import math

def sum_squares(n: int) -> int:
    total = 0
    for i in range(n):
        total += i * i
    return total

def main():
    n = 20_000_000
    t0 = time.perf_counter()
    result = sum_squares(n)
    t1 = time.perf_counter()
    print("[pure python] sum_squares")
    print(f"n={n}")
    print(f"result={result}")
    print(f"elapsed={t1 - t0:.3f}s")

if __name__ == "__main__":
    main()
