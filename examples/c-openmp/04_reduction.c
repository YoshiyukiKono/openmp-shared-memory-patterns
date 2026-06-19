#include <stdio.h>
#include <omp.h>

int main(void) {
    long long n = 10000000;
    long long sum = 0;

    #pragma omp parallel for reduction(+:sum)
    for (long long i = 1; i <= n; i++) {
        sum += i;
    }

    long long expected = n * (n + 1) / 2;

    printf("reduction example\n");
    printf("expected: %lld\n", expected);
    printf("actual:   %lld\n", sum);

    return 0;
}
