from math import dist


def get_input() -> list[list]:
    map: list[list] = []

    with open("./input.txt", "r") as input_file:
        for line in input_file:
            map.append(list(line.strip()))

    return map

def part_1(trees, map) -> int:
    squares_count = 0

    for tree in trees:
        for y in range(len(map) - tree[1]):
            if (tree[0], y + tree[1]) not in trees or y == 0:
                continue
            # Check the length of the side to see if there trees to complete the square
            found_tree = (tree[0], y + tree[1])
            print(found_tree)
            if (tree[0] + y, tree[1]) in trees and (tree[0] + y, tree[1] + y) in trees:
                squares_count += 1

    return squares_count

def part_2(trees) -> int:
    squares_count = 0

    for x, y in trees:
        for x2, y2 in trees:
            # Check  we aren't looking at the same tree
            if (x, y) == (x2, y2):
                continue
            # Get ditance between x and y coords
            distance_x = x2 - x
            distance_y = y2 - y

            # Use this distance to find matching corners in top and bottom right
            if (x - distance_y, y + distance_x) in trees and (x2 - distance_y, y2 + distance_x) in trees:
                squares_count += 1

    # Using this method we find the same square 4 times so divide by 4 before returning
    return squares_count // 4

def main():
    map = get_input()
    trees = set()

    for y in range(len(map)):
        for x in range(len(map[y])):
            if map[y][x] == "#":
                trees.add((x, y))

    print(part_1(trees, map))
    print(part_2(trees))

if __name__ == "__main__":
    main()
