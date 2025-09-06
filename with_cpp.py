import ctypes
import numpy as np
import time

# Load the compiled library
lib = ctypes.CDLL("./libsieve.so")  # or "sieve.dll" on Windows

# Define argument types
lib.sieve.argtypes = [
    ctypes.c_int,  # First argument: n (integer) → C++ expects int
    np.ctypeslib.ndpointer(
        dtype=np.int32,  # Second argument: array of 32-bit integers
        ndim=1,          # 1-dimensional
        flags="C_CONTIGUOUS"  # Must be contiguous in memory (row-major)
    ),
    ctypes.POINTER(ctypes.c_int)  # Third argument: pointer to an int (C++ will write the prime count here)
]

def sieve_cpp(n):
    # Allocate space for primes (worst case: n numbers)
    primes_out = np.zeros(n, dtype=np.int32)
    # Create a ctypes integer to hold the number of primes found (will be updated by C++ code)
    primes_count = ctypes.c_int(0)

    #   ctypes.byref(primes_count) -> pass a pointer so C++ can write the actual count
    lib.sieve(n, primes_out, ctypes.byref(primes_count))
    return primes_out[:primes_count.value]

# Benchmark
N = 200_000_000

print("Running sieve up to", N)

t0 = time.time()
primes_cpp = sieve_cpp(N)
print("C++ primes:", len(primes_cpp), "time:", time.time()-t0, "s")
