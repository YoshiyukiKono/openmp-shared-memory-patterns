#include <stdio.h>
#include <omp.h>

int main(void) {
    long long counter = 0;
    long long n = 1000000;

    #pragma omp parallel for
    for (long long i = 0; i < n; i++) {
        #pragma omp critical
        {
            counter++;
        }
    }

    printf("critical section example\n");
    printf("expected: %lld\n", n);
    printf("actual:   %lld\n", counter);
    printf("This is correct but often slower than reduction.\n");

    return 0;
}
