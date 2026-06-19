import time
import numpy as np
from numba import njit, prange

@njit(parallel=True)
def compute_acceleration(pos, mass, eps=1e-3):
    n = pos.shape[0]
    acc = np.zeros_like(pos)

    for i in prange(n):
        ax = 0.0
        ay = 0.0
        az = 0.0

        xi = pos[i, 0]
        yi = pos[i, 1]
        zi = pos[i, 2]

        for j in range(n):
            if i == j:
                continue

            dx = pos[j, 0] - xi
            dy = pos[j, 1] - yi
            dz = pos[j, 2] - zi

            r2 = dx * dx + dy * dy + dz * dz + eps * eps
            inv_r3 = 1.0 / (r2 ** 1.5)
            factor = mass[j] * inv_r3

            ax += dx * factor
            ay += dy * factor
            az += dz * factor

        acc[i, 0] = ax
        acc[i, 1] = ay
        acc[i, 2] = az

    return acc

def main():
    n = 2000
    rng = np.random.default_rng(7)
    pos = rng.normal(size=(n, 3)).astype(np.float64)
    mass = rng.random(n).astype(np.float64) + 0.1

    print("[numba parallel] educational N-body acceleration")
    compute_acceleration(pos[:10], mass[:10])  # compile

    t0 = time.perf_counter()
    acc = compute_acceleration(pos, mass)
    t1 = time.perf_counter()

    print(f"n={n}")
    print(f"acc_norm={np.linalg.norm(acc):.6f}")
    print(f"elapsed={t1 - t0:.3f}s")

if __name__ == "__main__":
    main()
