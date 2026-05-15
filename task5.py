n = int(input())
primes = set(number for number in range(2, n))

for prime in range(2, n):
    if prime in primes:
        non_primes = set(number for number in range(prime * 2, n, prime))
        primes = primes - non_primes

print(primes)
