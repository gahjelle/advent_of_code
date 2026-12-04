"""Advent of Code day 3, 2026: Foggy Forest."""

type Coord = tuple[int, int]


def parse_data(puzzle_input: str) -> set[Coord]:
    """Parse puzzle input."""
    return {
        (row, col)
        for row, line in enumerate(puzzle_input.splitlines())
        for col, char in enumerate(line)
        if char == "#"
    }


def part1(data: set[Coord]) -> int:
    """Solve part 1."""
    squares = set()
    for row, col in data:
        other = [
            (r, c)
            for r, c in data
            if r != row
            and c != col
            and (r, col) in data
            and (row, c) in data
            and abs(row - r) == abs(col - c)
        ]
        for r, c in other:
            squares.add(tuple(sorted([(r, c), (r, col), (row, c), (row, col)])))
    return len(squares)


def part2(data: set[Coord]) -> int:
    """Solve part 2.

    Based on a sine-cosine argument, we can argue with (row, col) and (r, c)
    being opposite corners in a square:

        (r - row, c - col) = (s cos t - s sin t, s sin t + s cos t)
                           = (b - a, a + b)

    Solving for a and b gives:

        a = (c - col - r + row) / 2
        b = (c - col + r - row) / 2

    The other corners in the square are (row - a, col + b) and (row + b, col + a).
    """
    squares = set()
    for row, col in sorted(data):
        other = [
            (r, c, int(a), int(b))
            for r, c in data
            if (a := (c - col - r + row) / 2, b := (c - col + r - row) / 2) != (0, 0)
            and (row + b, col + a) in data
            and (row - a, col + b) in data
        ]
        for r, c, a, b in other:
            corners = [(r, c), (row + b, col + a), (row - a, col + b), (row, col)]
            squares.add(tuple(sorted(corners)))
    return len(squares)


def draw_forest(trees: set[Coord]) -> None:
    """Draw one forest."""
    min_r, min_c = min(r for r, _ in trees), min(c for _, c in trees)
    max_r, max_c = max(r for r, _ in trees), max(c for _, c in trees)
    for row in range(min_r, max_r + 1):
        for col in range(min_c, max_c + 1):
            print("#" if (row, col) in trees else ".", end="")
        print()
