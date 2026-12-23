"""Exact checks of the totient preimages in the note. Run with Python 3.9 or later."""
from math import gcd

limit = 1_000_000
phi = list(range(limit + 1))
for p in range(2, limit + 1):
    if phi[p] == p:
        for j in range(p, limit + 1, p):
            phi[j] -= phi[j] // p

first = {}
second = {}
for m in range(1, limit + 1):
    n = gcd(m, phi[m])
    if n not in first:
        first[n] = m
    elif n not in second:
        second[n] = m
    r = m // n
    while (d := gcd(r, n)) > 1:
        r //= d
    b = n // gcd(n, phi[n])
    if gcd(r, phi[n] * phi[r]) != 1 or m != n * (b // gcd(b, phi[r])) * r:
        raise ArithmeticError((n, m, r))

pairs = 0
for n in range(1, 201):
    b = n // gcd(n, phi[n])
    if first[n] != n * b:
        raise ArithmeticError(n)
    for r in range(1, 1001):
        if gcd(r, n * phi[n] * phi[r]) != 1:
            continue
        m = n * r * (b // gcd(b, phi[r]))
        if m <= limit:
            pairs += 1
            if gcd(m, phi[m]) != n:
                raise ArithmeticError((n, r, m))

sharp = 0
for n in range(2, 1001):
    b = n // gcd(n, phi[n])
    if first[n] != n * b:
        raise ArithmeticError(n)
    if (n & (n - 1)) == 0:
        bound, attained = 3 * n, True
    else:
        bound = n * (2 * b + 1)
        attained = phi[2*b + 1] == 2*b
    candidate = min((n * p * (b // gcd(b, p - 1))
                     for p in range(2, limit // n + 1)
                     if phi[p] == p - 1 and (n * phi[n]) % p),
                    default=limit + 1)
    if candidate < bound or (bound <= limit and (candidate == bound) != attained):
        raise ArithmeticError((n, candidate, bound))
    if min(candidate, limit + 1) != second.get(n, limit + 1):
        raise ArithmeticError((n, candidate, second.get(n)))
    sharp += attained and bound <= limit

print("Decompositions checked:", limit)
print("Admissible pairs with n <= 200, r <= 1000, m <= 1000000:", pairs)
print("Least preimages checked for 2 <= n <= 1000:", 999)
print("Second preimages in range:", sum(n in second for n in range(2, 1001)))
print("Sharp bounds attained in range:", sharp)
print("First and second for 45:", first[45], second[45])
print("gcd(1225, phi(1225)):", gcd(1225, phi[1225]))
