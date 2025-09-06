// sieve.cpp
#include <vector>

extern "C" void sieve(int n, int* primes_out, int* primes_count) {
    std::vector<bool> prime(n+1, true);
    prime[0] = prime[1] = false;

    for(int i = 2; i*i <= n; i++) {
        if(prime[i]) {
            for(int j = i*i; j <= n; j += i)
                prime[j] = false;
        }
    }

    int count = 0;
    for(int i = 2; i <= n; i++) {
        if(prime[i]) {
            primes_out[count++] = i;
        }
    }
    *primes_count = count;
}
