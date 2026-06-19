# 1. Shared Memory vs Distributed Memory

Parallel computing has two major memory models.

## Shared memory

```text
Process
├── Thread 1
├── Thread 2
├── Thread 3
└── Thread 4

Shared heap / global memory
```

Threads can read and write the same variables.

This is the world of:

- OpenMP
- pthreads
- Java threads
- many Numba parallel loops

## Distributed memory

```text
Process 0 -> Memory 0
Process 1 -> Memory 1
Process 2 -> Memory 2
Process 3 -> Memory 3
```

Processes do not share memory. They communicate.

This is the world of:

- MPI
- mpi4py
- OpenMPI / MPICH
- PyTorch DDP at a conceptual level

## OpenMP is not OpenMPI

The names are painfully similar.

```text
OpenMP  = Open Multi-Processing
OpenMPI = an implementation of the MPI standard
```

OpenMP is for shared-memory parallel programming.

OpenMPI is an implementation of MPI, used for message passing.
