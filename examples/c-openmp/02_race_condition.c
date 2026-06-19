#include <stdio.h>
#include <omp.h>

int main(void) {
    long long counter = 0;
    long long n = 10000000;

    #pragma omp parallel for
    for (long long i = 0; i < n; i++) {
        counter++;
    }

    printf("race condition example\n");
    printf("expected: %lld\n", n);
    printf("actual:   %lld\n", counter);
    printf("The actual value may be smaller because counter++ is not atomic.\n");

    return 0;
}
