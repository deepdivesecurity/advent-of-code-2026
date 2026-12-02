# Rearrange the input
# Always start with all r's to the front, followed by v, b, g, y, & last o
# Use part-1.py to calculate distance from the output


def answer(input: str) -> str:
    # Put the available color options in order of greatest distance value
    options = "rvbgyo"

    # Sort the input based off of the greatest distance value priority
    result = "".join(sorted(input, key=options.index))

    return result


def main() -> None:

    input_file = input("Enter the input file path: ")

    with open(input_file, "r", encoding="utf-8") as file:
        content = "".join(file.read().split())

    new_order = answer(content)
    output_file = input("Enter the output file path: ")

    with open(output_file, "w", encoding="utf-8") as file:
        file.write(new_order)


if __name__ == "__main__":
    main()
