# 6. Scheduling

Not all loop iterations cost the same.

OpenMP lets you choose scheduling strategies:

```c
#pragma omp parallel for schedule(static)
```

or:

```c
#pragma omp parallel for schedule(dynamic)
```

Static scheduling divides work ahead of time.

Dynamic scheduling gives chunks to threads as they become available.

Static is simple and often fast. Dynamic helps when workload is uneven.
