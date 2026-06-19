#include <stdio.h>
#include <stdlib.h>
#include <omp.h>

#define ITER 50000000

typedef struct {
    long long value;
} cell_t;

typedef struct {
    long long value;
    char padding[64];
} padded_cell_t;

int main(void) {
    int threads = omp_get_max_threads();

    cell_t *cells = calloc(threads, sizeof(cell_t));
    padded_cell_t *padded = calloc(threads, sizeof(padded_cell_t));

    double t0 = omp_get_wtime();
    #pragma omp parallel
    {
        int tid = omp_get_thread_num();
        for (long long i = 0; i < ITER; i++) {
            cells[tid].value++;
        }
    }
    double t1 = omp_get_wtime();

    double t2 = omp_get_wtime();
    #pragma omp parallel
    {
        int tid = omp_get_thread_num();
        for (long long i = 0; i < ITER; i++) {
            padded[tid].value++;
        }
    }
    double t3 = omp_get_wtime();

    long long total1 = 0;
    long long total2 = 0;

    for (int i = 0; i < threads; i++) {
        total1 += cells[i].value;
        total2 += padded[i].value;
    }

    printf("false sharing demonstration\n");
    printf("threads=%d\n", threads);
    printf("without padding: total=%lld elapsed=%.3fs\n", total1, t1 - t0);
    printf("with padding:    total=%lld elapsed=%.3fs\n", total2, t3 - t2);
    printf("Padding often improves performance by reducing cache-line contention.\n");

    free(cells);
    free(padded);
    return 0;
}
