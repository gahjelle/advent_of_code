"""Advent of Code day 4, 2026: Perilous Pier."""

import itertools


def parse_data(puzzle_input: str) -> list[str]:
    """Parse puzzle input."""
    return puzzle_input.splitlines()


def part1(data: list[str]) -> int:
    """Solve part 1."""
    return sum(num_instructions(barcode) for barcode in data)


def part2(data: list[str]) -> int:
    """Solve part 2."""
    barcode = "".join(data)
    return num_instructions(barcode)


def num_instructions(barcode: str) -> int:
    """Calculate the number of instructions for the given barcode."""
    for num in range(1, len(barcode)):
        cycles = itertools.zip_longest(*itertools.batched(barcode, num))
        slots = [set(slot) - {None, "?"} for slot in (cycles)]
        if all(len(slot) <= 1 for slot in slots):
            return num

    return len(barcode)
