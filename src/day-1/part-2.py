import math
import re
from collections import Counter


def read_input(file_path: str) -> dict[str, int]:
    with open(file_path, "r", encoding="utf-8") as file:
        numbers = re.findall(r"\b\w+\b", file.read().lower())

    number_counts = Counter(numbers)
    return number_counts


def main() -> None:
    counts = read_input("assets/inputs/day1-input.txt")
    bottom_3 = counts.most_common()[-3:]

    result = math.prod(int(num) for num, count in bottom_3)

    print(f"Product of the bottom 3: {result}")


if __name__ == "__main__":
    main()
