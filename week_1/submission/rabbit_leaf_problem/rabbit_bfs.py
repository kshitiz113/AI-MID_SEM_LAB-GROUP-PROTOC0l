from collections import deque

def get_successors(state):
    successors = []
    empty_index = state.index(' ')
    for i, c in enumerate(state):
        if c == 'E':
            if i + 1 == empty_index:
                new_state = list(state)
                new_state[i], new_state[empty_index] = new_state[empty_index], new_state[i]
                successors.append(''.join(new_state))
            elif i + 2 == empty_index and state[i+1] in ['E', 'W']:
                new_state = list(state)
                new_state[i], new_state[empty_index] = new_state[empty_index], new_state[i]
                successors.append(''.join(new_state))
        elif c == 'W':
            if i - 1 == empty_index:
                new_state = list(state)
                new_state[i], new_state[empty_index] = new_state[empty_index], new_state[i]
                successors.append(''.join(new_state))
            elif i - 2 == empty_index and state[i-1] in ['E', 'W']:
                new_state = list(state)
                new_state[i], new_state[empty_index] = new_state[empty_index], new_state[i]
                successors.append(''.join(new_state))
    return successors

def bfs(start_state, goal_state):
    queue = deque([(start_state, [])])
    visited = set()
    while queue:
        state, path = queue.popleft()
        if state in visited:
            continue
        visited.add(state)
        path = path + [state]
        if state == goal_state:
            return path
        for successor in get_successors(state):
            queue.append((successor, path))
    return None

start_state = "EEE WWW"
goal_state = "WWW EEE"
solution = bfs(start_state, goal_state)
for step in solution:
    print(step)
