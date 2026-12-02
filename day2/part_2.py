from input import puzzle_input

starting_letter = "r"
waypoint_base = "roygbv"
remaining_waypoints = waypoint_base
current_position = waypoint_base.index(starting_letter)
moves = 0
new_instructions = []

def get_next_moves(required_waypoint, current_position):
    waypoint_index = waypoint_base.index(required_waypoint)
    # Travel the distance required forward
    if waypoint_index > current_position:
        next_move = waypoint_index - current_position
    # Travel an entire waypoint list round r to r
    elif waypoint_index == current_position:
        next_move = len(waypoint_base)
    # Loop around to the start of the next
    else:
        next_move = len(waypoint_base) - (current_position - waypoint_index)
    return next_move

for i in range(len(puzzle_input)):
    largest_move = ("", 0)
    # Find the largest move out of the reamining waypoints available
    for x in remaining_waypoints:
        next_moves = get_next_moves(x, current_position)
        if next_moves > largest_move[1]:
            largest_move = (x, next_moves)

    # Move robot to new position and waypoint from current input
    moves += largest_move[1]
    current_position = waypoint_base.index(largest_move[0])
    new_instructions.append(largest_move[0])
    puzzle_input = puzzle_input.replace(largest_move[0], "", 1)
    # Change remaining waypoints if removed all
    try:
        puzzle_input.index(largest_move[0])
    except ValueError:
        remaining_waypoints = remaining_waypoints.replace(largest_move[0], "")

    print(remaining_waypoints)
print(moves)
