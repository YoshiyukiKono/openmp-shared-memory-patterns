# Preface: Shared Memory as the Other Half of Parallel Computing

This book is a compact introduction to shared-memory parallel computing.

The previous book in the series may have focused on MPI collective communication. MPI feels close to clusters, Kubernetes, and distributed systems: many processes, many nodes, and explicit communication.

OpenMP is different.

OpenMP begins inside one machine.

```text
One machine
├── Core 1
├── Core 2
├── Core 3
└── Core 4

One RAM
```

The key idea is not "send a message to another node." The key idea is:

> multiple threads can access the same memory.

That is powerful, fast, and dangerous.

This book uses two practical routes:

- C + OpenMP for the classic HPC model
- Python + Numba for a modern beginner-friendly route

Numba is not OpenMP itself. But it lets Python users experience compiled loops and shared-memory CPU parallelism with very little ceremony.
