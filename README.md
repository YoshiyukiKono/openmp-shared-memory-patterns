# openmp-shared-memory-patterns

A compact Book-as-Code introduction to shared-memory parallel computing.

This repository is designed as a small companion book in a parallel / distributed computing series.

It focuses on:

- shared memory vs distributed memory
- threads vs processes
- OpenMP as a shared-memory parallel programming model
- Numba as a Python-friendly way to experience compiled and parallel loops
- race conditions, critical sections, reductions, scheduling, and false sharing
- how OpenMP relates to MPI and OpenMPI

## Position in the series

```text
01 parallel-computing-patterns
02 openmp-shared-memory-patterns
03 mpi-distributed-memory-patterns
04 mapreduce-distributed-data-patterns
05 cupy-cuda-patterns
06 slurm-cluster-patterns
07 kubernetes-hpc-patterns
08 pytorch-ddp-patterns
09 netket-patterns
```

This book is a sibling of the MPI book, not merely an advanced sequel.

```text
Parallel Computing
├── Shared Memory
│   └── OpenMP / Numba
└── Distributed Memory
    └── MPI / mpi4py / OpenMPI
```

## What you will run

Python / Numba examples:

```bash
make setup
make python-baseline
make numba-baseline
make numba-parallel
make numba-monte-carlo
make numba-nbody
```

C / OpenMP examples:

```bash
make openmp-hello
make openmp-race
make openmp-critical
make openmp-reduction
make openmp-schedule
make openmp-false-sharing
```

Docker examples:

```bash
make docker-build
make docker-run-all
```

## Requirements

### macOS local execution

Install Python packages:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Install an OpenMP-capable compiler.

Apple Clang does not provide OpenMP support by default. The easiest path on macOS is Homebrew LLVM:

```bash
brew install llvm
```

Then use the provided Makefile targets.

### Docker execution

Docker is the easiest fully reproducible path:

```bash
make docker-build
make docker-run-all
```

## Why this book exists

OpenMP is often introduced as a C/C++/Fortran pragma system, while Numba is introduced as a Python JIT compiler. This book treats both as gateways into the same conceptual world:

> using multiple CPU cores inside one shared-memory machine.

MPI scales out across processes and nodes. OpenMP scales up inside one node.
