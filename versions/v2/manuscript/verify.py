"""Check the finite arithmetic for Karttunen's radical-quotient conjecture."""

from math import gcd, isqrt, prod


def is_prime(candidate):
    return candidate >= 2 and all(
        candidate % divisor for divisor in range(2, isqrt(candidate) + 1)
    )


def main():
    primes = [candidate for candidate in range(2, 1001) if is_prime(candidate)]
    if len([prime for prime in primes if prime <= 23]) != 9:
        raise ArithmeticError("Incorrect count of primes up to 23")
    primorial = 1
    for prime in primes[:10]:
        primorial *= prime
    if primes[9:11] != [29, 31] or primorial != 6469693230 or primorial <= 3**20:
        raise ArithmeticError("Incorrect prime-product base bound")

    squarefree_numerator, squarefree_denominator = 1, 1
    prime_set = set(primes)
    for quotient in range(1, 1001):
        if quotient in prime_set:
            squarefree_numerator *= quotient + 1
            squarefree_denominator *= quotient
        if quotient == 23:
            cutoff_numerator = squarefree_numerator
            cutoff_denominator = squarefree_denominator
        if quotient == 1000:
            break
        unitary_numerator, unitary_denominator = 1, 1
        for prime in primes:
            if prime > quotient:
                break
            residual, power = quotient, prime
            while residual % prime == 0:
                residual //= prime
                power *= prime
            unitary_numerator *= power + 1
            unitary_denominator *= power
        scaled_squarefree_denominator = quotient * squarefree_denominator
        difference = (
            (unitary_numerator - 2 * unitary_denominator)
            * scaled_squarefree_denominator
            + squarefree_numerator * unitary_denominator
        )
        expected_equality = quotient in (1, 2, 4)
        if difference < 0 or (difference == 0) != expected_equality:
            raise ArithmeticError(f"Unexpected sign for B({quotient}) - 2")

    if squarefree_numerator * cutoff_denominator < 2 * cutoff_numerator * squarefree_denominator:
        raise ArithmeticError("P(1000) < 2 P(23)")
    print("Exact integer arithmetic: B(m) >= 2 for 1 <= m <= 999; equality exactly at m = 1, 2, 4.")
    print("P(1000) >= 2 P(23); nine primes up to 23; first ten primes multiply to 6469693230.")
    disagreements = []
    for integer in range(1, 241):
        support = [prime for prime in primes if integer % prime == 0]
        quotient = integer // prod(support)
        least_missing = next(prime for prime in primes if integer % prime != 0)
        divisors = [divisor for divisor in range(1, integer + 1) if integer % divisor == 0]
        unitary = sum(divisor for divisor in divisors if gcd(divisor, integer // divisor) == 1)
        squarefree = sum(divisor for divisor in divisors if all(divisor % (prime**2) for prime in support))
        if (quotient < least_missing) != (unitary + squarefree >= 2 * integer):
            disagreements.append((integer, quotient, least_missing, unitary, squarefree))
    if disagreements != [(240, 8, 7, 408, 72)]:
        raise ArithmeticError(f"Unexpected disagreements: {disagreements}")
    print("Direct divisor enumeration: the first indicator disagreement is at n = 240.")


if __name__ == "__main__":
    main()
