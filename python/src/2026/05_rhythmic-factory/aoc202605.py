"""Advent of Code day 5, 2026: Rhythmic Factory."""

import collections
import itertools


def parse_data(puzzle_input: str) -> list[str]:
    """Parse puzzle input."""
    return [button[1:-1] for button in puzzle_input.split()]


def part1(buttons: list[str]) -> int:
    """Solve part 1."""
    values = set()
    for pushes in itertools.product(buttons, repeat=3):
        value = 0
        for button in pushes:
            value = push(button, value)
            values.add(value)
    return sum(values)


def part2(buttons: list[str]) -> int:
    """Solve part 2."""
    return sum(bfs(buttons, max_num=9_999))


def push(button: str, value: int) -> int:
    """Push one button"""
    if button == "bksp":
        return value // 10
    elif button == "oct":
        return int(oct(value).removeprefix("0o"))
    elif "->" in button:
        a, _, b = button.partition("->")
        return int(str(value).replace(a, b))
    elif button.startswith("/"):
        return value // int(button.removeprefix("/"))
    elif button.startswith("*"):
        return value * int(button.removeprefix("*"))
    else:
        return value * 10 + int(button)


def bfs(buttons: list[str], max_num: int = 9_999) -> set[int]:
    """Do a breadth first search through all possible button combinations."""
    queue = collections.deque([0])
    seen = set()
    while queue:
        value = queue.popleft()
        if value in seen:
            continue
        seen.add(value)
        for button in buttons:
            new_value = push(button, value)
            if new_value <= max_num and new_value not in seen:
                queue.append(new_value)
    return seen
