# 5. Critical Section and Reduction

A critical section allows only one thread to enter a block at a time.

```c
#pragma omp critical
{
    sum += value;
}
```

This is safe but can be slow.

For summation, OpenMP provides a better pattern:

```c
#pragma omp parallel for reduction(+:sum)
for (int i = 0; i < n; i++) {
    sum += a[i];
}
```

Each thread keeps a local partial sum. At the end, OpenMP combines them.

This is conceptually close to MPI Reduce, but inside one shared-memory machine.
