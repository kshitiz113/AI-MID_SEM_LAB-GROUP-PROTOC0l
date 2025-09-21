import heapq
import random
import time
import sys

class Node:
    def __init__(self, state, parent=None, g=0, h=0):
        self.state = state
        self.parent = parent
        self.g = g
        self.h = h
        self.f = g + h

    def __lt__(self, other):
        return self.f < other.f

def heuristic(state, goal_state):
    # Number of misplaced tiles
    return sum(1 for i in range(9) if state[i] != 0 and state[i] != goal_state[i])

def get_successors(node):
    successors = []
    index = node.state.index(0)
    quotient, remainder = index // 3, index % 3
    moves = []

    if quotient == 0: moves += [3]
    if quotient == 1: moves += [-3, 3]
    if quotient == 2: moves += [-3]
    if remainder == 0: moves += [1]
    if remainder == 1: moves += [-1, 1]
    if remainder == 2: moves += [-1]

    for move in moves:
        im = index + move
        if 0 <= im < 9:
            new_state = list(node.state)
            new_state[index], new_state[im] = new_state[im], new_state[index]
            successors.append(new_state)
    return successors

def search_agent(start_state, goal_state):
    start_time = time.time()
    start_node = Node(start_state, None, 0, heuristic(start_state, goal_state))
    frontier = [(start_node.f, start_node)]
    visited = set()
    nodes_explored = 0

    # Print table header
    print(f"{'Node':<6}{'Frontier':<10}{'Visited':<10}{'Memory(bytes)':<15}{'Time(s)':<10}{'Energy(h)':<10}")
    print("-"*65)

    while frontier:
        max_frontier_size = len(frontier)
        _, node = heapq.heappop(frontier)
        nodes_explored += 1

        if tuple(node.state) in visited:
            continue
        visited.add(tuple(node.state))

        # Metrics for this node
        current_time = time.time() - start_time
        approx_memory = sys.getsizeof(frontier) + sys.getsizeof(visited)

        # Print metrics for each node
        print(f"{nodes_explored:<6}{max_frontier_size:<10}{len(visited):<10}{approx_memory:<15}{current_time:<10.4f}{node.h:<10}")

        if node.state == goal_state:
            path = []
            while node:
                path.append(node.state)
                node = node.parent
            return path[::-1]

        for successor_state in get_successors(node):
            if tuple(successor_state) not in visited:
                g = node.g + 1
                h = heuristic(successor_state, goal_state)
                successor_node = Node(successor_state, node, g, h)
                heapq.heappush(frontier, (successor_node.f, successor_node))

    return None

def generate_goal_state(start_state, depth):
    current_state = start_state.copy()
    for _ in range(depth):
        successors = get_successors(Node(current_state))
        current_state = random.choice(successors)
    return current_state

# ---------------- Example ----------------
start_state = [1, 4, 2, 0, 6, 5, 3, 8, 7]
D = 20
goal_state = generate_goal_state(start_state, D)

solution = search_agent(start_state, goal_state)

if solution:
    print("\nSolution found:")
    for i, step in enumerate(solution):
        print(f"Step {i}: {step[:3]} {step[3:6]} {step[6:]}")
else:
    print("No solution found.")
