#include <stdio.h>
#include <omp.h>

int main(void) {
    int n = 16;

    printf("schedule(dynamic, 1) example\n");

    #pragma omp parallel for schedule(dynamic, 1)
    for (int i = 0; i < n; i++) {
        int tid = omp_get_thread_num();

        // Artificial uneven work.
        volatile long long x = 0;
        for (long long k = 0; k < (long long)(n - i) * 1000000; k++) {
            x += k;
        }

        printf("iteration %2d handled by thread %d\n", i, tid);
    }

    return 0;
}
