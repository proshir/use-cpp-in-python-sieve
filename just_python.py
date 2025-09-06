import time

def sieve_python(n):
    primes = [True] * (n + 1)
    primes[0] = primes[1] = False
    for i in range(2, int(n**0.5) + 1):
        if primes[i]:
            for j in range(i*i, n+1, i):
                primes[j] = False
    return [i for i, p in enumerate(primes) if p]

N = 200_000_000
print("Running sieve up to", N)

t0 = time.time()
primes_py = sieve_python(N)   # smaller N, otherwise Python too slow
print("Python primes:", len(primes_py), "time:", time.time()-t0, "s")