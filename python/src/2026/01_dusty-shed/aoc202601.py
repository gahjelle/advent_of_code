"""Advent of Code day 1, 2026: Dusty Shed."""

from collections import Counter


def parse_data(puzzle_input: str) -> list[int]:
    """Parse puzzle input."""
    return [
        id
        for id, _ in Counter(
            int(line) for line in puzzle_input.splitlines()
        ).most_common()
    ]


def part1(data: list[int]) -> int:
    """Solve part 1."""
    first, second, third, *_ = data
    return first * second * third


def part2(data: list[int]) -> int:
    """Solve part 2."""
    *_, third, second, first = data
    return first * second * third
