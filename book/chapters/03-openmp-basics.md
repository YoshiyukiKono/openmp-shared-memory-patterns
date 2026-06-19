# 3. OpenMP Basics

OpenMP is usually seen in C, C++, or Fortran.

A typical OpenMP loop looks like this:

```c
#pragma omp parallel for
for (int i = 0; i < n; i++) {
    a[i] = b[i] + c[i];
}
```

The pragma tells the compiler:

> split this loop across multiple threads.

You control the number of threads with an environment variable:

```bash
OMP_NUM_THREADS=4 ./program
```

OpenMP is not a separate cluster runtime. It does not distribute work to another machine.

It uses CPU cores inside the same shared-memory machine.
