"""Advent of Code day 2, 2026: Fulminating Farmland."""

import functools
import itertools


def parse_data(puzzle_input: str) -> str:
    """Parse puzzle input."""
    return puzzle_input


def part1(data: str) -> int:
    """Solve part 1."""
    return calculate_distance(data)


def part2(data: str) -> int:
    """Solve part 2."""
    sorter = "rvbgyo".index
    return calculate_distance("".join(sorted(data, key=sorter)))


@functools.cache
def build_distance_table() -> dict[tuple[str, str], int]:
    """Build the table of distances between waypoints."""
    waypoints = "roygbv"
    return {
        (start, end): distance
        for idx, start in enumerate(waypoints)
        for distance, end in enumerate((waypoints * 2)[idx + 1 : idx + 7], start=1)
    }


def calculate_distance(program: str) -> int:
    """Calculate the distance of one program.

    ## Examples:

    r -> o -> y:  1 + 1 = 2

    >>> calculate_distance("oy")
    2

    r -> o -> b -> b -> v -> b:  1 + 3 + 6 + 1 + 5 = 16

    >>> calculate_distance("obbvb")
    16
    """
    distances = build_distance_table()
    steps = itertools.pairwise(f"r{program}")
    return sum(distances[start, end] for start, end in steps)
