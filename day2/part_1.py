from input import puzzle_input

starting_letter = "r"
waypoint_base = "roygbv"
current_position = waypoint_base.index(starting_letter)
moves = 0

for i in range(len(puzzle_input)):
    waypoint_index = waypoint_base.index(puzzle_input[i])
    print(waypoint_base)
    print("What we need: ", puzzle_input[i], waypoint_index)
    print("Where we are: ", waypoint_base[current_position], current_position)

    # Travel the distance required forward
    if waypoint_index > current_position:
        next_move = waypoint_index - current_position
    # Travel an entire waypoint list round r to r
    elif waypoint_index == current_position:
        next_move = len(waypoint_base)
    # Loop around to the start of the next
    else:
        next_move = len(waypoint_base) - (current_position - waypoint_index)

    moves += next_move
    current_position = waypoint_base.index(puzzle_input[i])
    print("Moves to get there: ", next_move)
    print("\n")

print(moves)
