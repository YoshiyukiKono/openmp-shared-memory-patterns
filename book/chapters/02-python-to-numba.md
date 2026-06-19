# 2. From Python Loops to Numba

Pure Python loops are expressive, but slow for numerical kernels.

Numba is a JIT compiler for Python numerical code.

```python
from numba import njit

@njit
def f(x):
    ...
```

The first call compiles the function. Later calls run compiled machine code.

This is important because many HPC kernels are loops:

- summation
- stencil computation
- Monte Carlo simulation
- N-body interaction
- finite difference methods

Numba gives Python users a gentle path into compiled numerical computing.
