from aoc import inputs


def find_grid_aligned_squares(grid: list[list]) -> list[list]:
    rows = len(grid)
    cols = len(grid[0])
    squares = []

    for r in range(rows):
        for c in range(cols):
            max_size = min(rows - 1 - r, cols - 1 - c)
            for size in range(1, max_size + 1):
                square = [(r, c), (r, c + size), (r + size, c + size), (r + size, c)]
                squares.append(square)

    return squares


def find_squares(grid: list[list]) -> list[list[tuple[int, int]]]:
    if not grid or not grid[0]:
        return []

    rows = len(grid)
    cols = len(grid[0])
    squares = []

    def in_bounds(r: int, c: int) -> bool:
        return 0 <= r < rows and 0 <= c < cols

    for r in range(rows):
        for c in range(cols):
            for dx in range(1, cols):
                for dy in range(0, rows):
                    b = (r + dy,      c + dx)
                    cc = (r + dy + dx, c + dx - dy)
                    d = (r + dx,      c - dy)
                    if in_bounds(*b) and in_bounds(*cc) and in_bounds(*d):
                        squares.append([(r, c), b, cc, d])

    return squares


def main() -> None:
    map = [list(row) for row in inputs.read_input("input.txt").splitlines()]
    possible_squares = find_grid_aligned_squares(map)

    squares = []
    for square in possible_squares:
        values = [
            map[point[0]][point[1]]
            for point in square
        ]
        if all(x == "#" for x in values):
            squares.append(square)

    print(f"Part 1: {len(squares)}")

    possible_squares = find_squares(map)

    squares = []
    for square in possible_squares:
        values = [
            map[point[0]][point[1]]
            for point in square
        ]
        if all(x == "#" for x in values):
            squares.append(square)

    print(f"Part 2: {len(squares)}")


if __name__ == "__main__":
    main()
