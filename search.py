import json
import heapq

# Load map data
with open("campus.json") as f:
    campus = json.load(f)
graph = campus["paths"]
distances = campus["distances"]

# ----- Uninformed Search -----
def bfs(start, goal):
    visited, queue = set(), [[start]]
    while queue:
        path = queue.pop(0)
        node = path[-1]
        if node == goal:
            return path
        elif node not in visited:
            for neighbour in graph.get(node, []):
                new_path = list(path)
                new_path.append(neighbour)
                queue.append(new_path)
            visited.add(node)
    return None

def dfs(start, goal):
    visited, stack = set(), [[start]]
    while stack:
        path = stack.pop()
        node = path[-1]
        if node == goal:
            return path
        elif node not in visited:
            for neighbour in graph.get(node, []):
                new_path = list(path)
                new_path.append(neighbour)
                stack.append(new_path)
            visited.add(node)
    return None

# ----- Informed Search (A*) -----
def heuristic(node, goal):
    # Simple heuristic: difference in string length (placeholder)
    return abs(len(node) - len(goal))

def a_star(start, goal):
    queue = [(0, [start])]
    visited = set()
    while queue:
        (cost, path) = heapq.heappop(queue)
        node = path[-1]
        if node == goal:
            return path
        if node not in visited:
            visited.add(node)
            for neighbour in graph.get(node, []):
                edge = f"{node}-{neighbour}"
                g = distances.get(edge, 1)
                h = heuristic(neighbour, goal)
                total = cost + g + h
                new_path = path + [neighbour]
                heapq.heappush(queue, (total, new_path))
    return None
