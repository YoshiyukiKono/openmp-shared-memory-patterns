# 10. Where This Fits

The key distinction is:

```text
OpenMP
= scale up inside one machine

MPI
= scale out across processes and nodes
```

In real HPC systems, both are often combined.

```text
Node 1
  MPI Rank 0
    Thread 1
    Thread 2
    Thread 3

Node 2
  MPI Rank 1
    Thread 1
    Thread 2
    Thread 3
```

This is hybrid MPI/OpenMP programming.

For the broader series:

- OpenMP helps you understand CPU cores, threads, race conditions, reductions, scheduling, and cache effects.
- MPI helps you understand process-level communication, collectives, and distributed memory.
- CUDA / CuPy moves the same question to GPUs.
- PyTorch DDP uses collective communication ideas for AI training.
- NetKet and quantum simulation often depend on these ideas under the hood.
