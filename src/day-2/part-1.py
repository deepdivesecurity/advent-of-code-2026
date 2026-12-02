def answer(input: str) -> int:
    options = "roygbv"
    curr = 0
    distance = 0

    # Loop through the input char by char
    for char in input:
        # Get the index of the next color to travel to (e.g. o == 1)
        next_char = options.index(char)

        # The number of steps needed to travel to the next color from the current color
        # Next color index - the current color index % 6 (number of total colors)
        steps = (next_char - curr) % 6

        # If the number of steps is 0, then that corresponds with a 6 step distance
        if steps == 0:
            distance += 6
        else:
            distance += steps

        curr = next_char

    return distance


def main() -> None:

    input_file = input("Enter the input file path: ")

    with open(input_file, "r", encoding="utf-8") as file:
        content = "".join(file.read().split())

    distance = answer(content)
    print(distance)


if __name__ == "__main__":
    main()
