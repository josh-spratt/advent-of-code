from aoc import inputs
from collections import Counter

WAYPOINT_PATTERN = [
    "r",
    "o",
    "y",
    "g",
    "b",
    "v",
]


def main() -> None:
    program = inputs.read_input("input.txt")

    distance_traveled = 0
    current_position = 0
    for waypoint in program:
        i = WAYPOINT_PATTERN.index(waypoint)
        distance = (i - current_position) % 6
        if distance == 0:
            distance = 6
        distance_traveled += distance
        current_position = i

    print(f"Part 1: {distance_traveled}")

    waypoint_counter = Counter(program)
    distance_traveled = 0
    current_position = 0
    while any(waypoint_counter.values()):
        for step in range(6):
            color = WAYPOINT_PATTERN[(current_position - step) % 6]
            if waypoint_counter[color] > 0:
                break
        distance_traveled += 6 - step
        waypoint_counter[color] -= 1
        current_position = (current_position - step) % 6

    print(f"Part 2: {distance_traveled}")


if __name__ == "__main__":
    main()
