import heapq
def reconstruct_path(came_from, current):
    """Backtracks from the goal to the start using the came_from map."""
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.append(current)
    return path[::-1] # Reverse it to get Start -> Goal


def a_star(grid, start, goal):

    rows, cols = len(grid), len(grid[0])
    neighbors = [(0, 1), (0, -1), (1, 0), (-1, 0)] # Right, Left, Down, Up

    # The 'Open Set' (priority queue) stores (priority, coordinates)
    # Priority is f(n) = g(n) + h(n)
    open_heap = []
    heapq.heappush(open_heap, (0, start))
    # Tracks the best path to a node
    came_from = {}
    # g_score: Cost from start to current node (default to infinity)
    g_score = { (r, c): float('inf') for r in range(rows) for c in range(cols) }
    g_score[start] = 0

    # f_score: Estimated total cost (g + heuristic)
    f_score = { (r, c): float('inf') for r in range(rows) for c in range(cols) }
    f_score[start] = abs(start[0] - goal[0]) + abs(start[1] - goal[1])

    # To keep track of what's in the heap for faster lookups
    open_set_hash = {start}

    while open_heap:
        # Pop the node with the lowest f_score
        current = heapq.heappop(open_heap)[1]
        open_set_hash.remove(current)

        if current == goal:
            return reconstruct_path(came_from, current)

        for dr, dc in neighbors:
            neighbor = (current[0] + dr, current[1] + dc)
            # Check boundaries and obstacles
            if (0 <= neighbor[0] < rows and 0 <= neighbor[1] < cols 
                and grid[neighbor[0]][neighbor[1]] == 0):
                # Distance from start to neighbor through current is 1 unit
                tentative_g_score = g_score[current] + 1
                if tentative_g_score < g_score[neighbor]:
                    # This path is better than any previous one! Record it.
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g_score
                    h = abs(neighbor[0] - goal[0]) + abs(neighbor[1] - goal[1])
                    f_score[neighbor] = tentative_g_score + h

                    if neighbor not in open_set_hash:
                        heapq.heappush(open_heap, (f_score[neighbor], neighbor))
                        open_set_hash.add(neighbor)
    return None # No path exists

# 0 = Path, 1 = Wall
grid = [
    [0, 0, 0, 0],
    [1, 1, 0, 1],
    [0, 0, 0, 0],
    [0, 1, 1, 0]
]


path = a_star(grid, (0, 0), (3, 3))
print('EXAMPLE 1')
print(f"Path Sequence: \n{path}")

#EXAMPLE 2

def a_star_social_graph(graph, start, goal, interest_heuristics):
    # Priority Queue: (f_score, current_person)
    open_heap = []
    heapq.heappush(open_heap, (interest_heuristics[start], start))
    
    came_from = {}
    g_score = {person: float('inf') for person in graph}
    g_score[start] = 0

    while open_heap:
        # Get person with lowest f_score (Estimated total distance)
        current = heapq.heappop(open_heap)[1]

        if current == goal:
            # Reconstruct the "Chain of Friends"
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            return " -> ".join(path[::-1])

        for neighbor in graph[current]:
            # Each friend is 1 hop away
            tentative_g_score = g_score[current] + 1
            
            if tentative_g_score < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g_score
                # f(n) = g(n) + h(n)
                f_score = tentative_g_score + interest_heuristics[neighbor]
                heapq.heappush(open_heap, (f_score, neighbor))

    return "No connection found."

# 1. The Social Graph (Who knows whom)
network = {
    'Alice': ['Bob', 'Charlie'],
    'Bob': ['Alice', 'David', 'Eve'],
    'Charlie': ['Alice', 'Frank'],
    'David': ['Bob', 'Zoe'],
    'Eve': ['Bob', 'Frank'],
    'Frank': ['Charlie', 'Eve', 'Zoe'],
    'Zoe': ['David', 'Frank']
}

# 2. Heuristic: Estimated distance to Zoe based on shared hobbies
# (Lower number means they are "closer" to Zoe's interests)
to_zoe_heuristic = {
    'Alice': 4,
    'Bob': 2,
    'Charlie': 3,
    'David': 1,
    'Eve': 2,
    'Frank': 1,
    'Zoe': 0
}

# 3. Execution
path = a_star_social_graph(network, 'Alice', 'Zoe', to_zoe_heuristic)
print('\nEXAMPLE 2')
print(f"Shortest Social Path: \n{path}")

