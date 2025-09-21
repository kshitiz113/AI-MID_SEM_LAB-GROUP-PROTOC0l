import heapq

class Node:
    def __init__(self, state, parent=None, g=0, h=0):
        self.state = state
        self.parent = parent
        self.g = g
        self.h = h
    def f(self):
        return self.g + self.h
    def __lt__(self, other):
        return self.f() < other.f()

def get_successors(state):
    successors = []
    board = [list(row) for row in state]
    directions = [(0,2),(0,-2),(2,0),(-2,0)]
    for i in range(7):
        for j in range(7):
            if board[i][j] == 'O':
                for dx, dy in directions:
                    x, y = i+dx, j+dy
                    midx, midy = i+dx//2, j+dy//2
                    if 0 <= x < 7 and 0 <= y < 7 and board[x][y] == '.' and board[midx][midy] == 'O':
                        new_board = [row[:] for row in board]
                        new_board[i][j] = '.'
                        new_board[midx][midy] = '.'
                        new_board[x][y] = 'O'
                        successors.append(tuple("".join(r) for r in new_board))
    return successors

def count_marbles(state):
    return sum(row.count('O') for row in state)

def backtrack(node):
    path = []
    while node:
        path.append(node.state)
        node = node.parent
    return path[::-1]

def uniform_cost_search(start_state, goal_count=1):
    frontier = []
    heapq.heappush(frontier, (0, Node(start_state)))
    visited = set()
    while frontier:
        _, node = heapq.heappop(frontier)
        if node.state in visited:
            continue
        visited.add(node.state)
        if count_marbles(node.state) == goal_count:
            return backtrack(node)
        for succ in get_successors(node.state):
            child = Node(succ, parent=node, g=node.g+1, h=0)
            heapq.heappush(frontier, (child.f(), child))
    return None

start_board = [
    "  OOO  ",
    "  OOO  ",
    "OOOOOOO",
    "OOO.OOO",
    "OOOOOOO",
    "  OOO  ",
    "  OOO  "
]
solution = uniform_cost_search(tuple(start_board))
print("Uniform Cost Search:")
print(len(solution), "steps")
