from heapq import heappush, heappop
from math import inf

# Define the initial and goal states
INITIAL_STATE = (1, 3, 4, 7, 0, 2, 5, 8, 6)
GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 0)

# Define possible moves (Up, Down, Left, Right)
MOVES = [(0, -1, 'Left'), (0, 1, 'Right'), (-1, 0, 'Up'), (1, 0, 'Down')]

def manhattan_distance(state):
    """Calculate the Manhattan Distance heuristic for a given state."""
    distance = 0
    for i in range(9):
        if state[i] != 0:  # Ignore the empty tile
            current_row, current_col = i // 3, i % 3
            goal_row, goal_col = (state[i] - 1) // 3, (state[i] - 1) % 3
            distance += abs(current_row - goal_row) + abs(current_col - goal_col)
    return distance

def get_blank_position(state):
    """Find the position of the blank tile (0) in the state."""
    return state.index(0)

def get_neighbors(state):
    """Generate all possible neighbor states by moving the blank tile."""
    blank_pos = get_blank_position(state)
    row, col = blank_pos // 3, blank_pos % 3
    neighbors = []

    for dr, dc, move_name in MOVES:
        new_row, new_col = row + dr, col + dc
        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_blank_pos = new_row * 3 + new_col
            new_state = list(state)
            new_state[blank_pos], new_state[new_blank_pos] = new_state[new_blank_pos], new_state[blank_pos]
            neighbors.append((tuple(new_state), move_name))
    return neighbors

def a_star_search(initial_state, goal_state):
    """Perform A* search to solve the sliding puzzle."""
    open_list = []
    heappush(open_list, (0, initial_state, 0, []))  # (f(n), state, g(n), path)
    closed_list = set()

    while open_list:
        f_n, current_state, g_n, path = heappop(open_list)

        print(f"Expanding node: {current_state} with f(n) = {f_n}")

        if current_state == goal_state:
            print("\nSolution found!")
            print(f"Solution sequence: {path}")
            return path

        if current_state in closed_list:
            continue

        closed_list.add(current_state)

        for neighbor, move_name in get_neighbors(current_state):
            if neighbor not in closed_list:
                h_n = manhattan_distance(neighbor)
                g_n_new = g_n + 1
                f_n_new = g_n_new + h_n
                heappush(open_list, (f_n_new, neighbor, g_n_new, path + [move_name]))

    print("\nNo solution exists.")
    return None

def main():
    print("Initial state:", INITIAL_STATE)
    print("Goal state:", GOAL_STATE)
    print("\nStarting A* search...\n")
    a_star_search(INITIAL_STATE, GOAL_STATE)

if __name__ == "__main__":
    main()