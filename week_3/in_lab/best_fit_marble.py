
import time, heapq

class Node:
    def __init__(self, st=[[2, 2, 1, 1, 1, 2, 2],
                           [2, 2, 1, 1, 1, 2, 2],
                           [1, 1, 1, 1, 1, 1, 1],
                           [1, 1, 1, 0, 1, 1, 1],
                           [1, 1, 1, 1, 1, 1, 1],
                           [2, 2, 1, 1, 1, 2, 2],
                           [2, 2, 1, 1, 1, 2, 2]],
                 prt=None, pCost=0, hVal=0):
        self.state = st
        self.parent = prt
        self.action = None
        self.pathCost = pCost
        self.h = hVal

    def f(self):
        return self.pathCost + self.h

    def __lt__(self, other):
        return self.f() < other.f()

goal = [[2, 2, 0, 0, 0, 2, 2],
        [2, 2, 0, 0, 0, 2, 2],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 1, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [2, 2, 0, 0, 0, 2, 2],
        [2, 2, 0, 0, 0, 2, 2]]

def goalTest(state):
    return state == goal

Total_nodes_expanded = 0

def heuristic(state):
    count = 0
    for i in range(7):
        for j in range(7):
            if state[i][j] == 1:
                count += 1
    return count - 1   # marbles left besides the goal one

def getSuccessors(node):
    ans = []
    dx2 = [0, 0, 2, -2]
    dy2 = [-2, 2, 0, 0]
    dx1 = [0, 0, 1, -1]
    dy1 = [-1, 1, 0, 0]

    for i in range(7):
        for j in range(7):
            if node.state[i][j] == 1:
                for k in range(4):
                    c2i = i + dy2[k]
                    c2j = j + dx2[k]
                    c1i = i + dy1[k]
                    c1j = j + dx1[k]
                    if c2i < 0 or c2i >= 7 or c2j < 0 or c2j >= 7:
                        continue
                    if node.state[c1i][c1j] == 0:
                        continue
                    if node.state[c2i][c2j] == 0:
                        stateCpy = [obj.copy() for obj in node.state]
                        child = Node(stateCpy, node, node.pathCost + 1)
                        child.state[c2i][c2j] = 1
                        child.state[c1i][c1j] = 0
                        child.state[i][j] = 0
                        child.action = [[i, j], [c2i, c2j]]
                        ans.append(child)
                        global Total_nodes_expanded
                        Total_nodes_expanded += 1
    return ans

def displayBoard(state):
    for row in state:
        print(row)

def allActions(goalNode):
    ans = []
    while goalNode.parent is not None:
        ans.append(goalNode.action)
        goalNode = goalNode.parent
    return ans[::-1]



# ---------- Algorithm 2: Best-First Search ----------
def BestFS():
    start_node = Node(hVal=heuristic(Node().state))
    frontier = []
    heapq.heappush(frontier, (start_node.h, start_node))
    explored = set()
    while frontier:
        _, curr = heapq.heappop(frontier)
        if tuple(map(tuple, curr.state)) in explored:
            continue
        explored.add(tuple(map(tuple, curr.state)))
        if goalTest(curr.state):
            return curr
        for child in getSuccessors(curr):
            child.h = heuristic(child.state)
            heapq.heappush(frontier, (child.h, child))
    return None

# ---------- Algorithm 3: A* Search ----------
def AStar():
    start_node = Node(hVal=heuristic(Node().state))
    frontier = []
    heapq.heappush(frontier, (start_node.f(), start_node))
    explored = set()
    while frontier:
        _, curr = heapq.heappop(frontier)
        if tuple(map(tuple, curr.state)) in explored:
            continue
        explored.add(tuple(map(tuple, curr.state)))
        if goalTest(curr.state):
            return curr
        for child in getSuccessors(curr):
            child.h = heuristic(child.state)
            heapq.heappush(frontier, (child.f(), child))
    return None


print("\nBest-First Search:")
start = time.time()
ans = BestFS()
print("Time:", time.time()-start)
print("Moves:", allActions(ans))