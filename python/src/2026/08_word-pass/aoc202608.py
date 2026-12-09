"""Advent of Code day 8, 2026: Word Pass."""

import functools
import itertools
import math
from dataclasses import dataclass


@dataclass
class Password:
    seed: str
    start: int
    length: int


def parse_data(puzzle_input: str) -> Password:
    """Parse puzzle input."""
    fields = {
        key: value.strip()
        for line in puzzle_input.splitlines()
        for key, _, value in [line.partition(":")]
    }
    return Password(
        # Use a dummy _ at front to allow 1-based indexing
        seed=f"_{fields['Seed']}",
        start=int(fields["Password start"]),
        length=int(fields["Password length"]),
    )


def part1(password: Password) -> str:
    """Solve part 1."""
    start, length = (password.start, password.length)
    return extend(password.seed, min_length=start + length)[start : start + length]


def part2(password: Password) -> str:
    """Solve part 2."""
    start, length = (password.start + 100_000_000_000_000, password.length)
    chars = [char(password.seed, idx) for idx in range(start, start + length)]
    return "".join(chars)


def extend(seed: str, min_length: int) -> str:
    """Extend the seed until it reaches at least min_length."""
    for n in itertools.count(start=1):
        if len(seed) >= min_length:
            return seed
        seed += seed[n : 2 * n][::-1]
    return ""


@functools.cache
def char(seed: str, idx: int) -> str:
    """Find the character at the given index.

    Use triangle numbers, where N(n) = n(n+1)/2. Using the abc-formula, we then
    see that n = (-1 + sqrt(1 + 8N)) / 2. Lower it slightly and round up to
    match the level properly: n ~ ceil(sqrt(8N) - 1) / 2.


    Let position be the index starting from after the seed (so the places that
    follow the triangle numbers).

    n is then the "level" in the triangle, and N is the last position at that
    level. The new index is found by counting through the level backwards.

    ## Examples

    >>> char("_abcde", idx=6)
    'a'

    >>> char("_abcde", idx=7)
    'c'

    >>> char("_abcde", idx=60)
    'd'
    """
    if idx < len(seed):
        return seed[idx]

    position = idx - len(seed) + 1
    n = math.ceil((math.sqrt(8 * position) - 1) / 2)
    N = n * (n + 1) // 2
    new_idx = n + (N - position)
    return char(seed, idx=new_idx)
