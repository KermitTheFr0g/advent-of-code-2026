
def get_input() -> list:
    barcodes = []
    with open("./input.txt", "r") as input_file:
        for line in input_file:
            barcodes.append(line.strip())

    return barcodes

def get_instructions_count(barcode: str) -> int:
    # Try each size incrementally, trying smallest size possible to find pattern
    for size in range(1, len(barcode) + 1):
        instructions = []
        # Use offset to find matching "columns" until we find valid pattern
        for offset in range(size):
            # Remove wildcards because they don't need to be compared
            removed_wild = set(barcode[offset::size]) - {"?"}
            instructions.append(len(removed_wild))

        instructions_valid = []
        for instruction_length in instructions:
            # Ensure all instructions in list are equal or more to 1
            instructions_valid.append(instruction_length <= 1)

        if all(instructions_valid):
            # If all instructions valid we found the min amount of instructions required
            return size

    return 0

def main():
    barcodes = get_input()
    total_instructions = 0

    for barcode in barcodes:
        total_instructions += get_instructions_count(barcode)

    print(total_instructions)

    single_barcode = ''.join(barcodes)
    print(get_instructions_count(single_barcode))

if __name__ == "__main__":
    main()
