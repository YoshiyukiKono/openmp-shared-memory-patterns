# 9. Monte Carlo and N-body Examples

Two useful kernels appear throughout scientific computing.

## Monte Carlo

Many random trials can be executed independently.

This is embarrassingly parallel.

## N-body

Each particle interacts with many others.

The naive form is O(N²), which makes it a useful demonstration of why compiled and parallel loops matter.

The N-body example in this repository is intentionally small and educational, not a production molecular dynamics code.
