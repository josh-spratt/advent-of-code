from aoc import inputs
from collections import Counter


def main() -> None:
    ids_list = [int(id.strip()) for id in inputs.read_input("input.txt").split()]
    id_counter = Counter(ids_list)

    top_three_ids = id_counter.most_common(3)
    print(f"Part 1: {top_three_ids[0][0] * top_three_ids[1][0] * top_three_ids[2][0]}")

    bottom_three_ids = id_counter.most_common()[:-4:-1]
    print(
        f"Part 2: {bottom_three_ids[0][0] * bottom_three_ids[1][0] * bottom_three_ids[2][0]}"
    )


if __name__ == "__main__":
    main()
