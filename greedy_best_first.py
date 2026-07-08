import heapq



GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)



class Node:
    def __init__(self, state, parent=None, move="", g=0):
        self.state = state
        self.parent = parent
        self.move = move
        self.g = g
        self.h = manhattan_distance(state)


    def __lt__(self, other):
        return self.h < other.h



def manhattan_distance(state):
    distance = 0

    for i in range(9):
        value = state[i]

        if value == 0:
            continue

        goal_index = GOAL.index(value)

        current_row, current_col = divmod(i, 3)
        goal_row, goal_col = divmod(goal_index, 3)

        distance += abs(current_row - goal_row) + abs(current_col - goal_col)

    return distance



def get_neighbors(state):
    neighbors = []

    blank = state.index(0)
    row, col = divmod(blank, 3)

    moves = [
        (-1, 0, "Up"),
        (1, 0, "Down"),
        (0, -1, "Left"),
        (0, 1, "Right")
    ]

    for dr, dc, move in moves:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_blank = new_row * 3 + new_col

            new_state = list(state)
            new_state[blank], new_state[new_blank] = new_state[new_blank], new_state[blank]

            neighbors.append((tuple(new_state), move))

    return neighbors



def print_board(state):
    for i in range(0, 9, 3):
        row = state[i:i + 3]
        print(" ".join("_" if x == 0 else str(x) for x in row))
    print()



def reconstruct_path(node):
    path = []

    while node:
        path.append(node)
        node = node.parent

    return path[::-1]



def greedy_best_first(start):
    open_list = []
    visited = set()

    start_node = Node(start)

    heapq.heappush(open_list, start_node)

    explored_nodes = 0

    while open_list:
        current = heapq.heappop(open_list)

        if current.state in visited:
            continue

        visited.add(current.state)
        explored_nodes += 1

        if current.state == GOAL:
            path = reconstruct_path(current)

            print("\nSolution Found!\n")

            for step, node in enumerate(path):
                print(f"Step {step}")

                if step > 0:
                    print("Move :", node.move)

                print(f"Path Cost g(n) : {node.g}")
                print(f"Heuristic h(n): {node.h}")

                print_board(node.state)

            print("Total Moves :", len(path) - 1)
            print("Path Cost   :", current.g)
            print("Nodes Explored :", explored_nodes)
            return

        for state, move in get_neighbors(current.state):
            if state not in visited:
                child = Node(
                    state=state,
                    parent=current,
                    move=move,
                    g=current.g + 1
                )

                heapq.heappush(open_list, child)

    print("No solution found.")



if __name__ == "__main__":

    # Slightly changed initial state:
    # 1 2 3
    # 4 5 6
    # _ 7 8
    start_state = (
        1, 2, 3,
        4, 5, 6,
        0, 7, 8
    )

    print("Initial State\n")
    print_board(start_state)

    greedy_best_first(start_state)