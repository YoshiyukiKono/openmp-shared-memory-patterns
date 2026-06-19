# 8. Parallel Numba

Numba can parallelize loops with:

```python
from numba import njit, prange

@njit(parallel=True)
def f(a):
    total = 0.0
    for i in prange(a.size):
        total += a[i]
    return total
```

`prange` tells Numba that loop iterations can run in parallel.

This resembles OpenMP's `parallel for`, but written in Python.

The model is still shared-memory CPU parallelism.
