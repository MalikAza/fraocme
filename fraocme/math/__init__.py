"""
Number theory and bit manipulation.

## When to use

Greatest common divisor and least common multiple of cycle lengths, primes and
factors, modular arithmetic, digit manipulation, bit flags. `gcd`, `lcm` and
`mod_pow` duplicate the standard library on purpose, to keep the vocabulary in
one place.

## Typical AoC example

Several loops meet again after the least common multiple of their lengths:

>>> from functools import reduce
>>> from fraocme.math import lcm, prime_factors, digits
>>> reduce(lcm, [4, 6, 10])
60
>>> prime_factors(60)
{2: 2, 3: 1, 5: 1}
>>> digits(1234)
[1, 2, 3, 4]
"""

from ._binary import (
    clear_bit,
    count_bits,
    get_bit,
    int_to_binary,
    is_power_of_two,
    set_bit,
    toggle_bit,
    xor_swap,
)
from ._number_theory import (
    chinese_remainder_theorem,
    digits,
    divisors,
    extended_gcd,
    from_digits,
    gcd,
    is_prime,
    lcm,
    mod_inverse,
    mod_pow,
    prime_factors,
    sieve_of_eratosthenes,
    sign,
    totient,
    wrap,
)

__all__ = [
    # Number theory - basics
    "sign",
    "digits",
    "from_digits",
    "wrap",
    "divisors",
    "gcd",
    "lcm",
    # Number theory - primes
    "is_prime",
    "prime_factors",
    "sieve_of_eratosthenes",
    # Number theory - modular arithmetic
    "extended_gcd",
    "mod_inverse",
    "mod_pow",
    "chinese_remainder_theorem",
    "totient",
    # Bit manipulation
    "count_bits",
    "get_bit",
    "set_bit",
    "clear_bit",
    "toggle_bit",
    "int_to_binary",
    "is_power_of_two",
    "xor_swap",
]
